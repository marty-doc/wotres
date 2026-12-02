# ls_dyn_object_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ls_dyn_object_cache
- **Objects:** 61
- **Updated:** 2026-12-02 11:21:42

## Objects

### ls_dyn_object_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/ls_dyn_object_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "DynObjectsBase", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "LSEffects", 
    "LSPrefabs", 
    "ResMgr", 
    "_LSDynObjects", 
    "absolute_import", 
    "dependency", 
    "getEffectSection", 
    "getPrefabPath", 
    "typing"
  ]
}

### ls_dyn_object_cache.DynObjectsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ls_dyn_object_cache.DynObjectsBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

**Additional Topics:** Damage and Destruction

### ls_dyn_object_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects

### ls_dyn_object_cache.DynObjectsBase.getHealPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### ls_dyn_object_cache.DynObjectsBase.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### ls_dyn_object_cache.DynObjectsBase.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### ls_dyn_object_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### ls_dyn_object_cache.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider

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

### ls_dyn_object_cache.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### ls_dyn_object_cache.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ls_dyn_object_cache.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### ls_dyn_object_cache.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### ls_dyn_object_cache.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### ls_dyn_object_cache.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ls_dyn_object_cache.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ls_dyn_object_cache.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ls_dyn_object_cache.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### ls_dyn_object_cache.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ls_dyn_object_cache.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### ls_dyn_object_cache.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### ls_dyn_object_cache.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### ls_dyn_object_cache.LSEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "PHASE_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### ls_dyn_object_cache.LSPrefabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BEAM_DAMAGE", 
    "BEAM_IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ls_dyn_object_cache._LSDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LSDynObjects__readEffect", 
    "_LSDynObjects__readPrefab", 
    "clear", 
    "destroy", 
    "getEffectSection", 
    "getPrefab", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### ls_dyn_object_cache._LSDynObjects._LSDynObjects__readEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

**Additional Topics:** Visual Effects

### ls_dyn_object_cache._LSDynObjects._LSDynObjects__readPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

**Additional Topics:** Damage and Destruction

### ls_dyn_object_cache._LSDynObjects.getEffectSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

**Additional Topics:** Visual Effects, Resources and Configuration, XML and Game Configuration

### ls_dyn_object_cache._LSDynObjects.getPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache.getEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Resources and Configuration, XML and Game Configuration

### ls_dyn_object_cache.getPrefabPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

## Relationships

- ls_dyn_object_cache._LSDynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects._LSDynObjects__readPrefab (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects.clear (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects._LSDynObjects__readEffect (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects.init (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects.getPrefab (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects.getEffectSection (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects - **DECLARES_METHOD** -> ls_dyn_object_cache._LSDynObjects.destroy (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.clear (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.init (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase - **DECLARES_METHOD** -> ls_dyn_object_cache.DynObjectsBase.destroy (Runtime class dictionary)
- ls_dyn_object_cache.LSPrefabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- ls_dyn_object_cache - **IMPORTS** -> CGF (Runtime module namespace reference)
- ls_dyn_object_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ls_dyn_object_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- ls_dyn_object_cache.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.start (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.exit (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.stop (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.shared (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_PROPERTY** -> ls_dyn_object_cache.IBattleSessionProvider.invitations (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> ls_dyn_object_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- ls_dyn_object_cache.LSEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)