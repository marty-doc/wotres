# gui.game_loading.state_machine.states.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.base
- **Objects:** 84
- **Updated:** 2026-12-02 11:05:44

## Objects

### gui.game_loading.state_machine.states.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "BaseState", 
    "BaseTickingState", 
    "BaseViewResourcesTickingState", 
    "CallbackDelayer", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "TickingMode", 
    "_StateWaiting", 
    "_logger", 
    "loggers", 
    "time", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseGroupTickingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "manualTick"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseGroupTickingStates.manualTick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState._releaseWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState._resetWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState.initWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseState.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.BaseTickingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_isSelfTicking", 
    "_nextTickTime", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_runSelfTick", 
    "_runTick", 
    "_start", 
    "_startTicker", 
    "_stepNumber", 
    "_stop", 
    "_stopTicker", 
    "_stopped", 
    "_task", 
    "_ticker", 
    "_tickingMode", 
    "clear", 
    "manualTick", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._runSelfTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._runTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._startTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._stopTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState._task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState.manualTick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseTickingState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._beforeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._onMinDurationTimeReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._selectResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.base.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.state_machine.states.base.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.base.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.StateEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.base.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base.TickingMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.base.TickingMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base.TickingMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Timers and Scheduling

### gui.game_loading.state_machine.states.base._StateWaiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_destroyOnStateClear", 
    "_event", 
    "_releaseOnStateExit", 
    "_resetOnStateEnter", 
    "_states", 
    "getEvent", 
    "getStateName", 
    "onStateClear", 
    "onStateEnter", 
    "onStateExit", 
    "release", 
    "reset", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.onStateClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.onStateEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.onStateExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._StateWaiting.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.base._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.game_loading.state_machine.states.base - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base.BaseState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base.BaseGroupTickingStates - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseGroupTickingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.StateEvent - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.StateEvent.getArgument (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.base.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getMachine (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isMachine (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.addChild (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getTransitions (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isSingular (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isInitial (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getHistoryStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isParallel (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.removeTransition (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isCompound (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.exit (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.addChildState (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isHistory (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isAtomic (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getInitial (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.removeChildState (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.addTransition (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.isFinal (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.removeChild (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getStateID (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.enter (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State.getFlags (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.State._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.base.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base - **IMPORTS** -> time (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base._StateWaiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.reset (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.getEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.onStateEnter (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.getStateName (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.onStateClear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.release (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.onStateExit (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base._StateWaiting.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.base - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.TickingMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.TickingMode - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.base.TickingMode._member_type_ (Runtime class dictionary)