# ArenaInfoComp7Component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaInfoComp7Component
- **Objects:** 74
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaInfoComp7Component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/ArenaInfoComp7Component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "ArenaInfoComp7Component", 
    "BATTLE_CTRL_ID", 
    "Comp7Keys", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "_SCOPE", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7BaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ArenaInfoComp7Component__invalidateRank", 
    "_ArenaInfoComp7Component__invalidateRanks", 
    "_ArenaInfoComp7Component__onNewVehicleListReceived", 
    "_ArenaInfoComp7Component__onVehicleAdded", 
    "_ArenaInfoComp7Component__sessionProvider", 
    "_ArenaInfoComp7Component__updateBannedVehicles", 
    "_ArenaInfoComp7Component__updateGameModeStats", 
    "_ArenaInfoComp7Component__updateVehicleBanList", 
    "_onAvatarReady", 
    "getCtrlScope", 
    "invalidateVehiclesInfo", 
    "onLeaveWorld", 
    "set_bannedVehicles", 
    "set_ranks", 
    "set_vehicleBanList"
  ], 
  "bases": [
    "ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ranks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.Comp7Keys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IS_QUAL_ACTIVE", 
    "RANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.Comp7Keys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.Comp7Keys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.Comp7Keys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IArenaVehiclesController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Vehicles, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoComp7Component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component._SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7Component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- ArenaInfoComp7Component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- ArenaInfoComp7Component._SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController - **DECLARES_METHOD** -> ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- ArenaInfoComp7Component.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- ArenaInfoComp7Component.Comp7Keys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- ArenaInfoComp7Component.Comp7Keys - **DECLARES_METHOD** -> ArenaInfoComp7Component.Comp7Keys._member_type_ (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys - **DECLARES_METHOD** -> ArenaInfoComp7Component.Comp7Keys.getSortingKeys (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys - **DECLARES_METHOD** -> ArenaInfoComp7Component.Comp7Keys.getKeys (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoComp7Component.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoComp7Component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ArenaInfoComp7Component.ArenaInfoComp7BaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **INHERITS** -> ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component - **DECLARES_METHOD** -> ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats (Runtime class dictionary)