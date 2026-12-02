# gui.game_control.screencast_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_control.screencast_controller
- **Objects:** 63
- **Updated:** 2026-12-02 11:05:29

## Objects

### gui.game_control.screencast_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/screencast_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IScreenCastController", 
    "ScreenCastController", 
    "absolute_import", 
    "dependency", 
    "getPlayerDatabaseID"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.IScreenCastController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ScreenCastController__checkDbID", 
    "_ScreenCastController__update", 
    "_dbID", 
    "_isBattleCtrlInit", 
    "_isSet", 
    "fini", 
    "invalidateArenaInfo", 
    "invalidateVehiclesInfo", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "sessionProvider"
  ], 
  "bases": [
    "skeletons.gui.game_control.IScreenCastController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation, Vehicles

### gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.ScreenCastController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.screencast_controller.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- gui.game_control.screencast_controller.IScreenCastController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.screencast_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.screencast_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.game_control.screencast_controller.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **INHERITS** -> skeletons.gui.game_control.IScreenCastController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.fini (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.onDisconnected (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController - **DECLARES_METHOD** -> gui.game_control.screencast_controller.ScreenCastController.onLobbyInited (Runtime class dictionary)
- gui.game_control.screencast_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.screencast_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)