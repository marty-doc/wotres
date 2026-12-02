# avatar_components.CombatEquipmentManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/avatar_components.CombatEquipmentManager
- **Objects:** 127
- **Updated:** 2026-12-02 10:57:27

## Objects

### avatar_components.CombatEquipmentManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/CombatEquipmentManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "BombersWing", 
    "CallbackDelayer", 
    "CombatEquipmentManager", 
    "CombatSelectedArea", 
    "Flock", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SmokeScreen", 
    "SoundGroups", 
    "VEHICLE_VIEW_STATE", 
    "Vector2", 
    "Vector3", 
    "_DebugFrontLine", 
    "_ENABLE_DEBUG_DRAW", 
    "_ENABLE_DEBUG_LOG", 
    "absolute_import", 
    "dependency", 
    "division", 
    "functools", 
    "helpers", 
    "math", 
    "math_utils", 
    "round_py2_style", 
    "vehicles", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CallbackDelayer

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Damage and Destruction

### avatar_components.CombatEquipmentManager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CombatEquipmentManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bombsCnt, areaWidth, areaLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Damage and Destruction, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eq, pos, direction, time, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, Events and Handlers

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.createEquipmentSelectedArea

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.lastSmokeInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setEquipmentApplicationPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, point, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setVFXVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.showCarpetBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.showHittingArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.testArtyStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.updatePlaneTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planeTrajectory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Ballistics and Shells, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider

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

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Damage and Destruction, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Client-Server Communication, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Damage and Destruction, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects, User Interface

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Ballistics and Shells, User Interface

### avatar_components.CombatEquipmentManager.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.SmokeScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Visual Effects

### avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__loadSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Visual Effects

### avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__stopSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Visual Effects

### avatar_components.CombatEquipmentManager.SmokeScreen.enableSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.SmokeScreen.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Visual Effects

### avatar_components.CombatEquipmentManager.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### avatar_components.CombatEquipmentManager.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### avatar_components.CombatEquipmentManager.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.CombatEquipmentManager.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.CombatEquipmentManager.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### avatar_components.CombatEquipmentManager.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### avatar_components.CombatEquipmentManager.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.CombatEquipmentManager.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.CombatEquipmentManager.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### avatar_components.CombatEquipmentManager.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### avatar_components.CombatEquipmentManager._DebugFrontLine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DebugFrontLine__onDeath", 
    "launch"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager._DebugFrontLine._DebugFrontLine__onDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager._DebugFrontLine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager._DebugFrontLine.launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (beginExplosionPos, endExplosionPos, areaWidth, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.CombatEquipmentManager._DebugFrontLine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager._ENABLE_DEBUG_DRAW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager._ENABLE_DEBUG_LOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### avatar_components.CombatEquipmentManager.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicle Customization, User Interface

### avatar_components.CombatEquipmentManager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- avatar_components.CombatEquipmentManager - **IMPORTS** -> CombatSelectedArea (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.set (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.flatDistTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.distTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.pitch (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.distSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.cross2D (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.scale (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.angle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.setVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.yaw (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.getVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.isZero (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.lengthSquared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.tuple (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.normalise (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.setPitchYaw (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.isReference (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.z (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.list (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.signedAngle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.flatDistSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.length (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.y (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector3.x (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector3.dot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> functools (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer.delayCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer.destroy (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CallbackDelayer.stopCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager._DebugFrontLine - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- avatar_components.CombatEquipmentManager._DebugFrontLine - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager._DebugFrontLine.launch (Runtime class dictionary)
- avatar_components.CombatEquipmentManager._DebugFrontLine - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager._DebugFrontLine._DebugFrontLine__onDeath (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.SmokeScreen - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.SmokeScreen.stop (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> math (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager.handleKey (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> math_utils (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> BombersWing (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> helpers (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> Flock (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.set (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.flatDistTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector2.y (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.tuple (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector2.length (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.normalise (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector2.lengthSquared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.distSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.distTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector2.x (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.angle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_PROPERTY** -> avatar_components.CombatEquipmentManager.Vector2.isReference (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.cross2D (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.getVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.scale (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.setVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.list (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.setPitchYaw (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.signedAngle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.flatDistSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 - **DECLARES_METHOD** -> avatar_components.CombatEquipmentManager.Vector2.dot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)