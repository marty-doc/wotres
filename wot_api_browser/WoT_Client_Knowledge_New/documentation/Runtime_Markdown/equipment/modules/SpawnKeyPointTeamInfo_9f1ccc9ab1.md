# SpawnKeyPointTeamInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SpawnKeyPointTeamInfo
- **Objects:** 78
- **Updated:** 2026-12-02 10:57:05

## Objects

### SpawnKeyPointTeamInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/SpawnKeyPointTeamInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ArcadeControlMode", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "SpawnKeyPointTeamInfo", 
    "SpawnKeyPointTeamInfoBase", 
    "absolute_import", 
    "dependency", 
    "nextTick"
  ]
}

### SpawnKeyPointTeamInfo.ArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Camera and View

### SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### SpawnKeyPointTeamInfo.ArcadeControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Damage and Destruction

### SpawnKeyPointTeamInfo.ArcadeControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Battle Interface and HUD

### SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### SpawnKeyPointTeamInfo.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### SpawnKeyPointTeamInfo.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow", 
    "_SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints", 
    "_avatar", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "set_spawnKeyPointsCloseTime"
  ], 
  "bases": [
    "battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase", 
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

**Additional Topics:** User Interface

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

**Additional Topics:** Entities and Components

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

**Additional Topics:** Entities and Components

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

**Additional Topics:** Damage and Destruction

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_avatar", 
    "_doLog", 
    "isVehiclePlaced", 
    "onDestroy", 
    "placed", 
    "set_availableSpawnKeyPoints", 
    "set_spawnKeyPointsCloseTime", 
    "set_teamSpawnKeyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

**Additional Topics:** Entities and Components

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

**Additional Topics:** Vehicles

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

**Additional Topics:** Damage and Destruction

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

## Relationships

- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **INHERITS** -> battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.enable (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.create (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.ArcadeControlMode.destroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid (Runtime property descriptor)
- SpawnKeyPointTeamInfo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed (Runtime property descriptor)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.start (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- SpawnKeyPointTeamInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)