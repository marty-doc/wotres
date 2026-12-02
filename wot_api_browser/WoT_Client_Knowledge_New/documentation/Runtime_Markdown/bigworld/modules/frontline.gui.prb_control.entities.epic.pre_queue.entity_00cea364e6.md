# frontline.gui.prb_control.entities.epic.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.pre_queue.entity
- **Objects:** 228
- **Updated:** 2026-12-02 10:59:16

## Objects

### frontline.gui.prb_control.entities.epic.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "EpicActionsValidator", 
    "EpicEntity", 
    "EpicEntryPoint", 
    "EpicMetaScheduler", 
    "EpicPermissions", 
    "EpicQueueCtx", 
    "EpicSquadEntryPoint", 
    "EpicVehiclesWatcher", 
    "FUNCTIONAL_FLAG", 
    "IConnectionManager", 
    "IEpicBattleMetaGameController", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SYSTEM_MESSAGES", 
    "SelectResult", 
    "SystemMessages", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "i18n", 
    "prequeue_storage_getter", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EpicActionsValidator__epicController", 
    "_createVehiclesValidator", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_EpicEntity__epicController", 
    "_EpicEntity__settingsCore", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "getQueueType", 
    "init", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EpicEntryPoint__connectionMgr", 
    "_EpicEntryPoint__epicController", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EpicMetaScheduler__checkEpicIsEnabled", 
    "_EpicMetaScheduler__doLeave", 
    "_EpicMetaScheduler__epicController", 
    "_EpicMetaScheduler__lobbyContext", 
    "_EpicMetaScheduler__onEpicSettingsUpdated", 
    "_EpicMetaScheduler__onPrimeTimeUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__checkEpicIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__onEpicSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__onPrimeTimeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicPermissions__epicCtrl", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_EpicVehiclesWatcher__getWillBeUnlockedVehicles", 
    "_VEH_STATE_PRIORITIES", 
    "_getUnsuitableVehicles", 
    "_getVehiclesCustomStates", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._EpicVehiclesWatcher__getWillBeUnlockedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, Battle Logic, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint._doCreate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.initiateConnection (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isConnected (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.serverUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setLastLogin (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.connectionMethod (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isDisconnected (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.areaID (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.loginName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.disconnect (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.url (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.lastLoginName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.availableHosts (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.databaseID (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.peripheryID (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IConnectionManager.isStandalone (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.all (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.clearStorages (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.isReady (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.revertSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applySetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applyStorages (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.interfaceScale (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.packSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.isSettingChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.serverSettings (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.previewSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.getSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.getApplyMethod (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.storages (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.options (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.applySettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.ISettingsCore.confirmChanges (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntryPoint.select (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._goToQueueUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.getPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.doSelectAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.getQueueType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._doQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._doDequeue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._exitFromQueueUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.queue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.leave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._makeQueueCtxByAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicEntity._createScheduler (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__onEpicSettingsUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__onPrimeTimeUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__doLeave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicMetaScheduler._EpicMetaScheduler__checkEpicIsEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._EpicVehiclesWatcher__getWillBeUnlockedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.entity.EpicVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)