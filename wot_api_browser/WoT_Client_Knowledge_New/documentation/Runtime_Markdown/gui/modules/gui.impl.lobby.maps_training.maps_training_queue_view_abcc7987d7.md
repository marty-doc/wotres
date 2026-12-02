# gui.impl.lobby.maps_training.maps_training_queue_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_queue_view
- **Objects:** 74
- **Updated:** 2026-12-02 11:12:34

## Objects

### gui.impl.lobby.maps_training.maps_training_queue_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_queue_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "IMapsTrainingController", 
    "MapsTrainingBaseView", 
    "MapsTrainingQueueModel", 
    "MapsTrainingQueueView", 
    "QUEUE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getCurrentTimestamp", 
    "prbEntityProperty", 
    "random"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BACKGROUND_ALPHA", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_onMouseOver3dScene", 
    "_onMoveSpace", 
    "_removeListeners", 
    "appLoader", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DELAY_DEFAULT", 
    "DELAY_LONG", 
    "DELAY_NORMAL", 
    "_initialize", 
    "getDelayStatus", 
    "getDescrTip", 
    "getIsDelay", 
    "getTime", 
    "onMenu", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onQuit", 
    "onShowNextTip", 
    "onShowPrevTip", 
    "setDelayStatus", 
    "setDescrTip", 
    "setIsDelay", 
    "setTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getDelayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getDescrTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getIsDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setDelayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setDescrTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setIsDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_MapsTrainingQueueView__createTime", 
    "_MapsTrainingQueueView__onArenaCreated", 
    "_MapsTrainingQueueView__onMenu", 
    "_MapsTrainingQueueView__onQuitButtonClick", 
    "_MapsTrainingQueueView__onShowNextTipClick", 
    "_MapsTrainingQueueView__onShowPrevTipClick", 
    "_MapsTrainingQueueView__queueCallback", 
    "_MapsTrainingQueueView__requestQueueInfo", 
    "_MapsTrainingQueueView__status", 
    "_MapsTrainingQueueView__stopUpdateScreen", 
    "_MapsTrainingQueueView__timerCallback", 
    "_MapsTrainingQueueView__tipNum", 
    "_MapsTrainingQueueView__updateTimer", 
    "_QUEUE_INFO_PARAMS_COUNT", 
    "_REQUEST_QUEUE_INFO_TIMEOUT", 
    "_TIPS_OF_ALL", 
    "_WAIT_TIME_AVG", 
    "_WAIT_TIME_LONG", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_removeListeners", 
    "itemsCache", 
    "mapsTrainingController", 
    "prbEntity"
  ], 
  "bases": [
    "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onQuitButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onShowNextTipClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onShowPrevTipClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__stopUpdateScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_queue_view.QUEUE_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_queue_view.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

## Relationships

- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingBaseView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_queue_view.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view - **IMPORTS** -> random (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_queue_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setDescrTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setIsDelay (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getDescrTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getDelayStatus (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.getIsDelay (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueModel.setDelayStatus (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **INHERITS** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onArenaCreated (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onShowNextTipClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView.prbEntity (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__stopUpdateScreen (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__requestQueueInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onQuitButtonClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__updateTimer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_queue_view.MapsTrainingQueueView._MapsTrainingQueueView__onShowPrevTipClick (Runtime class dictionary)