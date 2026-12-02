# gui.battle_control.controllers.team_bases_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.team_bases_ctrl
- **Objects:** 110
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.team_bases_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/team_bases_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BattleTeamsBasesController", 
    "BattleTeamsBasesPlayer", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "ITeamBasesListener", 
    "ITeamsBasesController", 
    "LOG_CURRENT_EXCEPTION", 
    "SoundGroups", 
    "TEAMS_IN_ARENA", 
    "ViewComponentsController", 
    "_AVAILABLE_TEAMS_NUMBERS", 
    "_BASE_CAPTURE_SOUND_NAME_ALLY", 
    "_BASE_CAPTURE_SOUND_NAME_ENEMY", 
    "_ENEMY_OFFSET_DISABLED_BY_GAMEPLAY", 
    "_UPDATE_POINTS_DELAY", 
    "absolute_import", 
    "createTeamsBasesCtrl", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "makeClientTeamBaseID", 
    "parseClientTeamBaseID", 
    "range", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleTeamsBasesController__addUpdateCallback", 
    "_BattleTeamsBasesController__arenaVisitor", 
    "_BattleTeamsBasesController__battleCtx", 
    "_BattleTeamsBasesController__callbackIDs", 
    "_BattleTeamsBasesController__captured", 
    "_BattleTeamsBasesController__clearUpdateCallback", 
    "_BattleTeamsBasesController__clearUpdateCallbacks", 
    "_BattleTeamsBasesController__clientIDs", 
    "_BattleTeamsBasesController__hasBaseID", 
    "_BattleTeamsBasesController__onRoundFinished", 
    "_BattleTeamsBasesController__onTeamChanged", 
    "_BattleTeamsBasesController__playCaptureSound", 
    "_BattleTeamsBasesController__points", 
    "_BattleTeamsBasesController__snap", 
    "_BattleTeamsBasesController__sounds", 
    "_BattleTeamsBasesController__stopCaptureSound", 
    "_BattleTeamsBasesController__stopCaptureSounds", 
    "_BattleTeamsBasesController__tickToUpdatePoints", 
    "_addCapturingTeamBase", 
    "_containsClientID", 
    "_getPoints", 
    "_getProgressRate", 
    "_getSnapDictForClientID", 
    "_removeBarEntry", 
    "_setSnapForClientID", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "clearViewComponents", 
    "getControllerID", 
    "getTeamBasePoints", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "isTeamBaseCaptured", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.ITeamsBasesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerTeam, baseTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._containsClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getProgressRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._removeBarEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, baseTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._updatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getProgressRate"
  ], 
  "bases": [
    "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer._getProgressRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturedTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.blockTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setOffsetForEnemyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.stopTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "removeTeamsBases"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.team_bases_ctrl.TEAMS_IN_ARENA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController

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

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.team_bases_ctrl._AVAILABLE_TEAMS_NUMBERS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_step", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_len", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_stop", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_start", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "future.types.newrange.newrange"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl._BASE_CAPTURE_SOUND_NAME_ALLY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

base_capture_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl._BASE_CAPTURE_SOUND_NAME_ENEMY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

base_capture_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl._UPDATE_POINTS_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.team_bases_ctrl.createTeamsBasesCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.g_playerEvents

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

### gui.battle_control.controllers.team_bases_ctrl.makeClientTeamBaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.parseClientTeamBaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.team_bases_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.team_bases_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.team_bases_ctrl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.defaultdict - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> future.types.newrange.newrange (Instance found in module global namespace)
- gui.battle_control.controllers.team_bases_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._containsClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._removeBarEntry (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getPoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.stopTeamBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturedTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.blockTeamBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.updateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setNoBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.team_bases_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.team_bases_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)