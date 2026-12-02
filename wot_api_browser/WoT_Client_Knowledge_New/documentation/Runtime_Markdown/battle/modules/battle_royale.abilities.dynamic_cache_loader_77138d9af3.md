# battle_royale.abilities.dynamic_cache_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.dynamic_cache_loader
- **Objects:** 56
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.dynamic_cache_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DynamicObjectsCacheLoader", 
    "DynamicObjectsCacheLoaderSystem", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "Math", 
    "NetworkComponents", 
    "ResMgr", 
    "Vehicle", 
    "_getPlayerVehicleImpl", 
    "_getTrapOrRepairPointDescr", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "effectsFromSection", 
    "logging", 
    "makeCallbackWeak", 
    "vehicles"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DynamicObjectsCacheLoader__getEffectConfig", 
    "_DynamicObjectsCacheLoader__onResourceLoaded", 
    "_onUpdateObservedVehicleData", 
    "activate", 
    "deactivate", 
    "guiSessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__getEffectConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectP, position, scaleRatio, pointDescr, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DynamicObjectsCacheActivated", 
    "DynamicObjectsCacheDeactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Controls and Input, Social Features and Communication

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Security and Validation, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader._getPlayerVehicleImpl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (who)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.dynamic_cache_loader._getTrapOrRepairPointDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.dynamic_cache_loader._logger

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### battle_royale.abilities.dynamic_cache_loader.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.dynamic_cache_loader.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

## Relationships

- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem.update (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.activate (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__getEffectConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__onResourceLoaded (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> Vehicle (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> Math (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> NetworkComponents (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader - **IMPORTS** -> BigWorld (Runtime module namespace reference)