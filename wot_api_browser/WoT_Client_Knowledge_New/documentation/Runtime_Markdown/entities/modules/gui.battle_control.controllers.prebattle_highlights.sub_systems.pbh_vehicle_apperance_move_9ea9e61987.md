# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover
- **Objects:** 87
- **Updated:** 2026-12-02 11:04:11

## Objects

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BasePbhSubSystem", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IBattleSessionProvider", 
    "PbhVehicleAppearanceMover", 
    "TransformComponent", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "getPointTransformComponent", 
    "logging", 
    "typing", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PbhVehicleAppearanceMover__getVehicleEntities", 
    "_PbhVehicleAppearanceMover__moveVehicles", 
    "_PbhVehicleAppearanceMover__resetVehiclePositions", 
    "_PbhVehicleAppearanceMover__sessionProvider", 
    "_vehiclesWaiter", 
    "clear", 
    "getPresentingVehiclesData", 
    "historicalOutfitCompliance", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._vehiclesWaiter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.getPresentingVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.historicalOutfitCompliance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationPYR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationYPR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.transform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationPYR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationYPR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldTransform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover._logger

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.getPointTransformComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.registerObject (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldPosition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.scale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.transform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldTransform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.position (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.set (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent._cancel (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.is_set (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.wait (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.getPresentingVehiclesData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.historicalOutfitCompliance (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._vehiclesWaiter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)