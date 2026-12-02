# ArenaInfoBRComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaInfoBRComponent
- **Objects:** 68
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaInfoBRComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/ArenaInfoBRComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AirDropEvent", 
    "ArenaInfoBRComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "List", 
    "absolute_import", 
    "dependency", 
    "functools", 
    "g_eventBus", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.AirDropEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArenaInfoBRComponent__guiSessionProvider", 
    "_ArenaInfoBRComponent__launch", 
    "_ArenaInfoBRComponent__showGuiMarker", 
    "_onAvatarReady", 
    "battleRoyaleComponent", 
    "notifyLaunchPosition", 
    "onLeaveWorld", 
    "set_defeatedTeams", 
    "set_isRespawnTimeFinished", 
    "set_nextDropWave"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment, position, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment, position, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentId, position, launchTime, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaInfoBRComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider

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

### ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### ArenaInfoBRComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoBRComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### ArenaInfoBRComponent.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoBRComponent.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoBRComponent.List"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- ArenaInfoBRComponent.AirDropEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ArenaInfoBRComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaInfoBRComponent - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- ArenaInfoBRComponent.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- ArenaInfoBRComponent.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- ArenaInfoBRComponent.List - **DECLARES_METHOD** -> ArenaInfoBRComponent.List._gorg (Runtime class dictionary)
- ArenaInfoBRComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- ArenaInfoBRComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer.destroy (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer - **DECLARES_METHOD** -> ArenaInfoBRComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- ArenaInfoBRComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent (Runtime property descriptor)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent - **DECLARES_METHOD** -> ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch (Runtime class dictionary)
- ArenaInfoBRComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfoBRComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoBRComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- ArenaInfoBRComponent - **IMPORTS** -> functools (Runtime module namespace reference)
- ArenaInfoBRComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)