# gui.training_room_external_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.training_room_external_handlers
- **Objects:** 19
- **Updated:** 2026-12-02 11:17:41

## Objects

### gui.training_room_external_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/training_room_external_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "RegularVehiclesWatcher", 
    "TrainingRoomBaseHandler", 
    "absolute_import", 
    "collectTrainingRoomExternalHandlers", 
    "g_eventDispatcher", 
    "getAllTrainingRoomHandlers", 
    "getTrainingRoomHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.RegularVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.training_room_external_handlers.TrainingRoomBaseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getAdditionalInfo", 
    "getArenaData", 
    "getArenaFilter", 
    "getClientMessageData", 
    "getIcon", 
    "getMaxPlayersInTeam", 
    "getObserverValidator", 
    "getPrebattleLimits", 
    "getPrebattlePropertyChecker", 
    "getVehicleWatcherType", 
    "isEnabledForGuiTypeName", 
    "playerReadyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.collectTrainingRoomExternalHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.training_room_external_handlers.getAllTrainingRoomHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.training_room_external_handlers.getTrainingRoomHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.training_room_external_handlers - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.training_room_external_handlers.RegularVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo (Runtime class dictionary)