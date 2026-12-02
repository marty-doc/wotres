# LSVehicleDissolveComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleDissolveComponent
- **Objects:** 75
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleDissolveComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleDissolveComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleDissolveComponent", 
    "VehiclePartsTuple", 
    "_DISSOLVE_FACTOR_STEP", 
    "_DISSOLVE_FULL_FACTOR", 
    "_DISSOLVE_INSTANT_FACTOR", 
    "_DISSOLVE_TIME_TICK", 
    "_INSTANT_DISSOLVE_TIME_PASSED", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### LSVehicleDissolveComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSVehicleDissolveComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider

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

### LSVehicleDissolveComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleDissolveComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### LSVehicleDissolveComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### LSVehicleDissolveComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### LSVehicleDissolveComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### LSVehicleDissolveComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### LSVehicleDissolveComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleDissolveComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleDissolveComponent.LSVehicleDissolveComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehicleDissolveComponent__dissolve", 
    "_LSVehicleDissolveComponent__hideModel", 
    "_LSVehicleDissolveComponent__onAppearanceReady", 
    "_LSVehicleDissolveComponent__onModelChanged", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__dissolve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__hideModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onModelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.LSVehicleDissolveComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclePartsTuple(chassis, hull, turret, gun)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehiclePartsTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehiclePartsTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### LSVehicleDissolveComponent.VehiclePartsTuple.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple.hull

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent.VehiclePartsTuple.turret

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### LSVehicleDissolveComponent._DISSOLVE_FACTOR_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.015

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent._DISSOLVE_FULL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent._DISSOLVE_INSTANT_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.95

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleDissolveComponent._DISSOLVE_TIME_TICK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### LSVehicleDissolveComponent._INSTANT_DISSOLVE_TIME_PASSED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSVehicleDissolveComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__dissolve (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onAppearanceReady (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__hideModel (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent.onDestroy (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent - **DECLARES_METHOD** -> LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onModelChanged (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer - **DECLARES_METHOD** -> LSVehicleDissolveComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSVehicleDissolveComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleDissolveComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleDissolveComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleDissolveComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_METHOD** -> LSVehicleDissolveComponent.VehiclePartsTuple._make (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.VehiclePartsTuple.hull (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_METHOD** -> LSVehicleDissolveComponent.VehiclePartsTuple._replace (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.VehiclePartsTuple.chassis (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_METHOD** -> LSVehicleDissolveComponent.VehiclePartsTuple._asdict (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.VehiclePartsTuple.turret (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple - **DECLARES_PROPERTY** -> LSVehicleDissolveComponent.VehiclePartsTuple.gun (Runtime property descriptor)
- LSVehicleDissolveComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)