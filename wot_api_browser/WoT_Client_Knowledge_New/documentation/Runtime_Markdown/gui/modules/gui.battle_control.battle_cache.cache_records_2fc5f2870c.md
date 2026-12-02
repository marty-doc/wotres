# gui.battle_control.battle_cache.cache_records

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.battle_cache.cache_records
- **Objects:** 97
- **Updated:** 2026-12-02 11:03:56

## Objects

### gui.battle_control.battle_cache.cache_records

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/battle_cache/cache_records.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AbstractCacheRecord", 
    "BRInitialModules", 
    "CACHE_RECORDS_IDS", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "RelationsCacheRecord", 
    "TmpBRProgressionCacheRecord", 
    "_IGNORE_LIST_FORMAT", 
    "_IGNORE_LIST_RECORD_FORMAT", 
    "_IGNORE_LIST_SIZE_FORMAT", 
    "_IGNORE_LIST_SIZE_LEN", 
    "_MODULE_LIST_FORMAT", 
    "_MODULE_LIST_RECORD_FORMAT", 
    "_MODULE_LIST_SIZE_FORMAT", 
    "_MODULE_LIST_SIZE_LEN", 
    "_RELATIONS_KEYS_LIST_FORMAT", 
    "_RELATIONS_SIZE_FORMAT", 
    "_RELATIONS_SIZE_LEN", 
    "_RELATIONS_VALUES_LIST_FORMAT", 
    "_Relations", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "listvalues", 
    "struct", 
    "weakref", 
    "zip"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "get", 
    "getRecordID", 
    "load", 
    "pack", 
    "save", 
    "sessionProvider", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.BRInitialModules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRecordID"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.BRInitialModules.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.BRInitialModules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CACHE_RECORDS_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "INITIAL_MODULES", 
    "RELATIONS", 
    "TMP_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_cache.cache_records.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RelationsCacheRecord__addRelation", 
    "_RelationsCacheRecord__checkRelation", 
    "_RelationsCacheRecord__removeRelation", 
    "addFriend", 
    "addIgnored", 
    "addTmpIgnored", 
    "clear", 
    "getRecordID", 
    "isFriend", 
    "isIgnored", 
    "isTmpIgnored", 
    "pack", 
    "removeFriend", 
    "removeIgnored", 
    "removeTmpIgnored", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__addRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__checkRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__removeRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addModule", 
    "getModules", 
    "getRecordID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.addModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}L

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<B{}L{}B

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_SIZE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<B

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_SIZE_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}i

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<B{}i

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_SIZE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<B

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_SIZE_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._RELATIONS_KEYS_LIST_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}L

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._RELATIONS_SIZE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<B

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._RELATIONS_SIZE_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._RELATIONS_VALUES_LIST_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}B

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records._Relations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FRIEND", 
    "IGNORED", 
    "TMP_IGNORED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_cache.cache_records.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.cache_records.zip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.battle_cache.cache_records.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.defaultdict - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **INHERITS** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__removeRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__checkRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__addRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.BRInitialModules - **INHERITS** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.BRInitialModules - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.BRInitialModules.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **INHERITS** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.addModule (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getModules (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.load (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.get (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.save (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records._Relations - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records - **IMPORTS** -> struct (Runtime module namespace reference)
- gui.battle_control.battle_cache.cache_records.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.zip - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.zip.next (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CACHE_RECORDS_IDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.battle_cache.cache_records - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)