# gui.prb_control.entities.random.pre_queue.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.random.pre_queue.vehicles_watcher
- **Objects:** 12
- **Updated:** 2026-12-02 11:15:29

## Objects

### gui.prb_control.entities.random.pre_queue.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/random/pre_queue/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_REGULAR", 
    "BaseVehiclesWatcher", 
    "RegularVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.RegularVehiclesWatcher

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.random.pre_queue.vehicles_watcher.RegularVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)