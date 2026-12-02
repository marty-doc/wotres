# battle_royale.gui.battle_control.controllers.radar_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.radar_ctrl
- **Objects:** 97
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.radar_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "IRadarController", 
    "IRadarListener", 
    "IReplayRadarListener", 
    "RadarController", 
    "RadarReplayController", 
    "RadarResponseCode", 
    "ViewComponentsController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "activateRadar", 
    "addRuntimeView", 
    "removeRuntimeView", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.activateRadar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarReadinessTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "radarActivated", 
    "radarActivationFailed", 
    "radarInfoReceived", 
    "radarIsReady", 
    "reset", 
    "startTimeOut", 
    "timeOutDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivationFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.startTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.timeOutDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setCoolDownTimeSnapshot"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener.setCoolDownTimeSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_RadarController__INITIAL_VALUE", 
    "_RadarController__callbackID", 
    "_RadarController__canActivate", 
    "_RadarController__cancelCallback", 
    "_RadarController__clearRadarData", 
    "_RadarController__dynamicViews", 
    "_RadarController__getRadarRadius", 
    "_RadarController__guiSessionProvider", 
    "_RadarController__notifyRadarActivated", 
    "_RadarController__onRadarInfoReceived", 
    "_RadarController__onUpdateObservedVehicleData", 
    "_RadarController__onVehicleEnterWorld", 
    "_RadarController__radarReadinessTime", 
    "_calcActualTime", 
    "_getRadarCooldownTotalTime", 
    "_iterAllListeners", 
    "_launchReloadCallback", 
    "_notifyRadarReloaded", 
    "_notifyTimeOutStarted", 
    "activateRadar", 
    "addRuntimeView", 
    "clearViewComponents", 
    "getControllerID", 
    "removeRuntimeView", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController", 
    "gui.battle_control.arena_info.interfaces.IRadarController", 
    "Event.EventsSubscriber"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__canActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__clearRadarData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__getRadarRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__notifyRadarActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onRadarInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._calcActualTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._getRadarCooldownTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._iterAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._launchReloadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyRadarReloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyTimeOutStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.activateRadar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarReadinessTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CB_UPDATE_TICK_DELAY", 
    "_CB_UPDATE_TIMEOUT", 
    "_RadarReplayController__cancelUpdateCB", 
    "_RadarReplayController__currentTime", 
    "_RadarReplayController__ticksSinceLastUpdate", 
    "_RadarReplayController__updateCbId", 
    "_RadarReplayController__updateTimeOut", 
    "_launchReloadCallback", 
    "_notifyCoolDowntTime", 
    "_notifyTimeOutStarted", 
    "stopControl"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__cancelUpdateCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__updateTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._launchReloadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyCoolDowntTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyTimeOutStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarResponseCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWN", 
    "DESTROYED_VEHICLE", 
    "FAILURE", 
    "SUCCESS", 
    "WRONG_ARENA_PERIOD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.radar_ctrl._logger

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

## Relationships

- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IRadarController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **INHERITS** -> Event.EventsSubscriber (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onRadarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._calcActualTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyRadarReloaded (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyTimeOutStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__notifyRadarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__clearRadarData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._getRadarCooldownTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._launchReloadCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._iterAllListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadiness (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.activateRadar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__cancelCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__getRadarRadius (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.activateRadar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadiness (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarResponseCode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.reset (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.startTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivationFailed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarIsReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.timeOutDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.radar_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **INHERITS** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._launchReloadCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyCoolDowntTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__cancelUpdateCB (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyTimeOutStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__updateTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener - **INHERITS** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener.setCoolDownTimeSnapshot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)