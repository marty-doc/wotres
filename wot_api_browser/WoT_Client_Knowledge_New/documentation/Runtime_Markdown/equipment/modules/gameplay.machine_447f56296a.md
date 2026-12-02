# gameplay.machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gameplay.machine
- **Objects:** 40
- **Updated:** 2026-12-02 11:00:04

## Objects

### gameplay.machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleReplay", 
    "BattleReplayMachine", 
    "BlockingStateClearObserver", 
    "GameplayStateMachine", 
    "HAS_DEV_RESOURCES", 
    "StateMachine", 
    "_logger", 
    "absolute_import", 
    "create", 
    "logging", 
    "states"
  ]
}

### gameplay.machine.BattleReplayMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.machine.BattleReplayMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.BattleReplayMachine"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Resources and Configuration

### gameplay.machine.BlockingStateClearObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.machine.BlockingStateClearObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.machine.BlockingStateClearObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.machine.BlockingStateClearObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.machine.BlockingStateClearObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.machine.GameplayStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "offline", 
    "online", 
    "start"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gameplay.machine.GameplayStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

**Additional Topics:** Resources and Configuration

### gameplay.machine.GameplayStateMachine.offline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.GameplayStateMachine.online

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.GameplayStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### gameplay.machine.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

**Additional Topics:** Events and Handlers

### gameplay.machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

**Additional Topics:** Store and Purchases

### gameplay.machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

**Additional Topics:** Timers and Scheduling

### gameplay.machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

**Additional Topics:** Platform and System Integration

### gameplay.machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine._logger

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

**Additional Topics:** Logging and Diagnostics

### gameplay.machine.create

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gameplay.machine - **IMPORTS** -> logging (Runtime module namespace reference)
- gameplay.machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.removeState (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.isMachine (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.stop (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.connect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.disconnect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.post (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.getStateByID (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.addState (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._process (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.start (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine.isRunning (Runtime class dictionary)
- gameplay.machine.StateMachine - **DECLARES_METHOD** -> gameplay.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gameplay.machine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gameplay.machine.BattleReplayMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gameplay.machine.BattleReplayMachine - **DECLARES_METHOD** -> gameplay.machine.BattleReplayMachine.configure (Runtime class dictionary)
- gameplay.machine - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gameplay.machine - **IMPORTS** -> gameplay.states (Runtime module namespace reference)
- gameplay.machine.GameplayStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gameplay.machine.GameplayStateMachine - **DECLARES_METHOD** -> gameplay.machine.GameplayStateMachine.start (Runtime class dictionary)
- gameplay.machine.GameplayStateMachine - **DECLARES_METHOD** -> gameplay.machine.GameplayStateMachine.configure (Runtime class dictionary)
- gameplay.machine.GameplayStateMachine - **DECLARES_PROPERTY** -> gameplay.machine.GameplayStateMachine.online (Runtime property descriptor)
- gameplay.machine.GameplayStateMachine - **DECLARES_PROPERTY** -> gameplay.machine.GameplayStateMachine.offline (Runtime property descriptor)
- gameplay.machine.BlockingStateClearObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gameplay.machine.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.machine.BlockingStateClearObserver.onExitState (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.machine.BlockingStateClearObserver.isObservingState (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.machine.BlockingStateClearObserver.clear (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.machine.BlockingStateClearObserver.onEnterState (Runtime class dictionary)