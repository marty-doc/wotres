# battleground.loot_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.loot_object
- **Objects:** 49
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.loot_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/loot_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "SteelHunterDynamicObjectsCachingManager", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "loadLootById", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleDynamicObjectsCache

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

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_object.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.loot_object.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.loot_object.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.loot_object.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.loot_object.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.loot_object.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.loot_object.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.loot_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SteelHunterDynamicObjectsCachingManager__cachePrefabs", 
    "_SteelHunterDynamicObjectsCachingManager__dynamicObjectsCache", 
    "_SteelHunterDynamicObjectsCachingManager__getConfig", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__cachePrefabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_object._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battleground.loot_object.loadLootById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.loot_object - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.loot_object - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager - **INHERITS** -> CGF.System (Runtime class __bases__)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager - **DECLARES_METHOD** -> battleground.loot_object.SteelHunterDynamicObjectsCachingManager.activate (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager - **DECLARES_METHOD** -> battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__getConfig (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager - **DECLARES_METHOD** -> battleground.loot_object.SteelHunterDynamicObjectsCachingManager.deactivate (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager - **DECLARES_METHOD** -> battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__cachePrefabs (Runtime class dictionary)
- battleground.loot_object - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.loot_object - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.loot_object - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battleground.loot_object.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)