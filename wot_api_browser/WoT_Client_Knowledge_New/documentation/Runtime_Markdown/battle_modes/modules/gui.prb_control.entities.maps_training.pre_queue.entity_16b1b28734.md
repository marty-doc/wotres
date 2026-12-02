# gui.prb_control.entities.maps_training.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.maps_training.pre_queue.entity
- **Objects:** 99
- **Updated:** 2026-12-02 11:15:28

## Objects

### gui.prb_control.entities.maps_training.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "IMapsTrainingController", 
    "LOG_DEBUG", 
    "MapsTrainingActionsValidator", 
    "MapsTrainingEntity", 
    "MapsTrainingEntryPoint", 
    "MapsTrainingPermissions", 
    "MapsTrainingQueueCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "dependency", 
    "g_eventDispatcher", 
    "prequeue_storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Sound and Audio, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.maps_training.pre_queue.entity.QUEUE_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.maps_training.pre_queue.entity.prequeue_storage_getter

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.maps_training.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.reset (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.init (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.maps_training.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)