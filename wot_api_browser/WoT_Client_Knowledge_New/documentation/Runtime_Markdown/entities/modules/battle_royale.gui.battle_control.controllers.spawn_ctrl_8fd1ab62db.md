# battle_royale.gui.battle_control.controllers.spawn_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.spawn_ctrl
- **Objects:** 92
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_control.controllers.spawn_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "IBattleSessionProvider", 
    "INotificationManagerListener", 
    "ISpawnController", 
    "ISpawnListener", 
    "LOG_ERROR", 
    "PeriodicNotifier", 
    "SpawnController", 
    "VIEW_ALIAS", 
    "ViewComponentsController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "sf_battle", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.spawn_ctrl.COUNTDOWN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificationManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener.addNotificationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showSpawnPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController.showSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "closeSpawnPoints", 
    "componentChanged", 
    "onSelectPoint", 
    "setSpawnPoints", 
    "showSpawnPoints", 
    "updateBlockToResurrectTime", 
    "updateCloseTime", 
    "updateLives", 
    "updatePoint", 
    "updateRespawnTime", 
    "updateTeammateRespawnTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.closeSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.componentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.onSelectPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.setSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.showSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateBlockToResurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, livesLeft, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updatePoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, pointId, prevPointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateRespawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateTeammateRespawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_SpawnController__closeSpawnPoints", 
    "_SpawnController__createNotifier", 
    "_SpawnController__onIngameMenuDisposed", 
    "_SpawnController__onViewAddedToContainer", 
    "_SpawnController__sessionProvider", 
    "_SpawnController__updateCloseTime", 
    "_app", 
    "_getDeltaTime", 
    "addRuntimeView", 
    "chooseSpawnKeyPoint", 
    "closeSpawnPoints", 
    "componentChanged", 
    "getControllerID", 
    "lives", 
    "placeVehicle", 
    "removeRuntimeView", 
    "setViewComponents", 
    "setupCloseTime", 
    "showRespawnPoints", 
    "showSpawnPoints", 
    "startControl", 
    "stopControl", 
    "updateBlockToResurrectTimer", 
    "updateLives", 
    "updateRespawnTimer", 
    "updateTeamSpawnKeyPoints", 
    "updateTeammateRespawnTime", 
    "viewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController", 
    "gui.battle_control.arena_info.interfaces.ISpawnController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__closeSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__createNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__onIngameMenuDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__onViewAddedToContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__updateCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._getDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.chooseSpawnKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.closeSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.componentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.lives

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.placeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.setupCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, closeTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.showRespawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.showSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateBlockToResurrectTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateRespawnTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateTeamSpawnKeyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateTeammateRespawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teammateRespawnTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.viewComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController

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

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.spawn_ctrl._logger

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

### battle_royale.gui.battle_control.controllers.spawn_ctrl.sf_battle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **INHERITS** -> gui.battle_control.arena_info.interfaces.ISpawnController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateTeamSpawnKeyPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateBlockToResurrectTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__onIngameMenuDisposed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.componentChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.closeSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.lives (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__createNotifier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__closeSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.viewComponents (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateRespawnTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__updateCloseTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.setupCloseTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._SpawnController__onViewAddedToContainer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.chooseSpawnKeyPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.showSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.updateTeammateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.placeVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._app (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.showRespawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.SpawnController._getDeltaTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateCloseTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.showSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.onSelectPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateBlockToResurrectTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.closeSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updateTeammateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.updatePoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.setSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener.componentChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.sf_battle - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.INotificationManagerListener.addNotificationManager (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.spawn_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnController.showSpawnPoints (Runtime class dictionary)