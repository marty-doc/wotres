# last_stand.gui.battle_control.controllers.battle_gui_controller_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.battle_gui_controller_base
- **Objects:** 115
- **Updated:** 2026-12-02 11:20:27

## Objects

### last_stand.gui.battle_control.controllers.battle_gui_controller_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "EventBattleGoal", 
    "EventManager", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "LSBattleGUIControllerBase", 
    "VEHICLE_VIEW_STATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventBattleGoal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Maps and Environment

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Client-Server Communication, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Damage and Destruction, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Maps and Environment

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_TIME_TO_END_NOTIFY", 
    "_UPDATE_PERIOD", 
    "_getAliveAllyVehicles", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_isPlayerVehicle", 
    "_onHideBattleHint", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_removeBattleCommunicationMarkers", 
    "_showRelevantBattleHint", 
    "_update", 
    "_updateBuff", 
    "addVehicleMarkerIcon", 
    "applyBuff", 
    "arenaPhases", 
    "battleHintsCtrl", 
    "currentGoal", 
    "getControllerID", 
    "guiSessionProvider", 
    "isVehicleHidden", 
    "isVehicleInvulnerable", 
    "onFactorsReady", 
    "removeVehicleMarkerIcon", 
    "setVehicleHidden", 
    "setVehicleInvulnerable", 
    "startControl", 
    "stopControl", 
    "unApplyBuff", 
    "vehicleMarkerIcons"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getAliveAllyVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getHintParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getRelevantGoal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onHideBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPhases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, prev, lastPhase, isTimerAlarmEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._removeBattleCommunicationMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._showRelevantBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevGoal, newGoal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._updateBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.addVehicleMarkerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.applyBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.battleHintsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.currentGoal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleInvulnerable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.onFactorsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.removeVehicleMarkerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isHidden)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleInvulnerable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isInvulnerable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.unApplyBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.vehicleMarkerIcons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller_base._logger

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.g_playerEvents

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventBattleGoal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.hasAnyListener (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.clear (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.register (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.onFactorsReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.unApplyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.removeVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.applyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.vehicleMarkerIcons (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.addVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._showRelevantBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.currentGoal (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._updateBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._isPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onHideBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.battleHintsCtrl (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getAliveAllyVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event.clear (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)