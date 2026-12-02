# battle_royale.gui.battle_control.controllers.vehicles_count_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.vehicles_count_ctrl
- **Objects:** 82
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_CTRL_ID", 
    "Event", 
    "IBattleSessionProvider", 
    "IVehicleCountController", 
    "IVehicleCountListener", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "VehicleCountController", 
    "absolute_import", 
    "dependency", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "updateAttachedVehicle", 
    "updateLives"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "setFrags", 
    "setLives", 
    "setPlayerVehicleAlive", 
    "setTotalCount", 
    "setVehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frags, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setPlayerVehicleAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, teams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, vehicles, teamsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleCountController__calculateVehicleCount", 
    "_VehicleCountController__sessionProvider", 
    "_VehicleCountController__setViewData", 
    "_VehicleCountController__updateAliveStatus", 
    "_VehicleCountController__updateData", 
    "_VehicleCountController__updateFrags", 
    "_VehicleCountController__updateFriends", 
    "_VehicleCountController__updateVehicleInfo", 
    "_onDefeatedTeamsUpdated", 
    "addRuntimeView", 
    "addVehicleInfo", 
    "getControllerID", 
    "getEnemiesCount", 
    "getEnemiesTeamCount", 
    "getFriendCount", 
    "getTeamCount", 
    "getTotalCount", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "removeRuntimeView", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "updateAttachedVehicle", 
    "updateLives", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IVehicleCountController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__calculateVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__setViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateAliveStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._onDefeatedTeamsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getEnemiesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getEnemiesTeamCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getFriendCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getTeamCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setTotalCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener.setLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehicleCountController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__setViewData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getTeamCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehicleStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getTotalCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateArenaInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getFriendCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__calculateVehicleCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._onDefeatedTeamsUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateAliveStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getEnemiesTeamCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateVehicleInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateAttachedVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getEnemiesCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController._VehicleCountController__updateFriends (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.updateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.addVehicleInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.VehicleCountController.invalidateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.Event.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountController.updateAttachedVehicle (Runtime class dictionary)