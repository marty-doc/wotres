# gui.prb_control.entities.mapbox.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.pre_queue.entity
- **Objects:** 114
- **Updated:** 2026-12-02 11:15:25

## Objects

### gui.prb_control.entities.mapbox.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "IMapboxController", 
    "LOG_DEBUG", 
    "MapboxActionsValidator", 
    "MapboxEntity", 
    "MapboxEntryPoint", 
    "MapboxPermissions", 
    "MapboxScheduler", 
    "MapboxVehiclesWatcher", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "SpecialModeQueueCtx", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter", 
    "typing", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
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
    "init", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxEntryPoint__mapboxController", 
    "_getFilterStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint._getFilterStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MapboxPermissions__mapboxController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxScheduler__mapboxController", 
    "_MapboxScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler._MapboxScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MapboxVehiclesWatcher__itemsCache", 
    "_MapboxVehiclesWatcher__lobbyContext", 
    "_MapboxVehiclesWatcher__mapboxCtrl", 
    "_MapboxVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PREBATTLE_ACTION_NAME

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

### gui.prb_control.entities.mapbox.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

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

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity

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

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint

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

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber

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

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.PrimeTimeStatus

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

### gui.prb_control.entities.mapbox.pre_queue.entity.QUEUE_TYPE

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

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult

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

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.mapbox.pre_queue.entity.g_currentVehicle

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

### gui.prb_control.entities.mapbox.pre_queue.entity.g_eventDispatcher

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

### gui.prb_control.entities.mapbox.pre_queue.entity.prequeue_storage_getter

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

### gui.prb_control.entities.mapbox.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.entity.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler._MapboxScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint._getFilterStates (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.MapboxEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)