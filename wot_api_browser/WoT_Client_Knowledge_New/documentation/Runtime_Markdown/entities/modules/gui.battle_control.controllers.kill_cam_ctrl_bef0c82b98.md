# gui.battle_control.controllers.kill_cam_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.kill_cam_ctrl
- **Objects:** 96
- **Updated:** 2026-12-02 11:04:08

## Objects

### gui.battle_control.controllers.kill_cam_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/kill_cam_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DeathCamEvent", 
    "DistanceMarkerData", 
    "Enum", 
    "Event", 
    "GunMarkerData", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ImpactMarkerData", 
    "KillCamInfoMarkerType", 
    "KillCameraController", 
    "Math", 
    "ROUND_HALF_EVEN", 
    "_logger", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent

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

### gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DistanceMarkerData(projectile, phaseDuration, impactPoint, isAttackerSpotted, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactPoint", 
    "isAttackerSpotted", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DistanceMarkerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DistanceMarkerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.impactPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.isAttackerSpotted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.mechanicsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.phaseDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.projectile

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.Enum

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

### gui.battle_control.controllers.kill_cam_ctrl.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GunMarkerData(projectile, phaseDuration, simulatedKillerGunInfo, projectileOrigin, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile", 
    "projectileOrigin", 
    "simulatedKillerGunInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GunMarkerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GunMarkerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.mechanicsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.phaseDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectile

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectileOrigin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.simulatedKillerGunInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImpactMarkerData(projectile, phaseDuration, impactType, victimIsNotSpotted, relativeArmor, causeOfDeath)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "causeOfDeath", 
    "impactType", 
    "phaseDuration", 
    "projectile", 
    "relativeArmor", 
    "victimIsNotSpotted"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Battle Logic, Detection and Visibility

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImpactMarkerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImpactMarkerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.causeOfDeath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.impactType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.phaseDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.projectile

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.relativeArmor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.victimIsNotSpotted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_KillCameraController__buildDistanceMarkerData", 
    "_KillCameraController__buildGunMarkerData", 
    "_KillCameraController__buildImpactMarkerData", 
    "_KillCameraController__guiSessionProvider", 
    "changeCameraState", 
    "changeKillCamModeState", 
    "getControllerID", 
    "killCamInterrupted", 
    "killCamModeActive", 
    "killCamModeEffectsPlaced", 
    "respawnRequested", 
    "simulationSceneActive", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildDistanceMarkerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, projectile, phaseDuration, hasSpottedData, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildGunMarkerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, projectile, phaseDuration, simulatedKillerGunInfo, hasSpottedData, hasAttackerVehicle, unspottedOrigin, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildImpactMarkerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, projectile, phaseDuration, playerRelativeArmor, playerIsSpotted, causeOfDeath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeCameraState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeKillCamModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamInterrupted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unspottedOrigin, simulatedKillerGunInfo, projectile, phaseDurations, hasSpottedData, hasAttackerVehicle, playerRelativeArmor, playerIsSpotted, totalSceneDuration, causeOfDeath, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeEffectsPlaced

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Battle Modes and Scenarios, Visual Effects

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.respawnRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.simulationSceneActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.ROUND_HALF_EVEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_HALF_EVEN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl._logger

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

### gui.battle_control.controllers.kill_cam_ctrl.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.kill_cam_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.victimIsNotSpotted (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.impactType (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.causeOfDeath (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.relativeArmor (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildGunMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeActive (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamInterrupted (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildDistanceMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.simulationSceneActive (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeEffectsPlaced (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeKillCamModeState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildImpactMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeCameraState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.respawnRequested (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.isAttackerSpotted (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.impactPoint (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent.EventType (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent.State (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectileOrigin (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.simulatedKillerGunInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)