# wg_async

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/wg_async
- **Objects:** 99
- **Updated:** 2026-12-02 11:23:49

## Objects

### wg_async

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/wg_async.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncObject", 
    "AsyncQueue", 
    "AsyncReturn", 
    "AsyncScope", 
    "AsyncSemaphore", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_DEBUG_DEV_NICE", 
    "LOG_WARNING", 
    "SoftException", 
    "TimeoutError", 
    "_AlwaysReadyFuture", 
    "_AsyncExecutor", 
    "_BrokenPromiseResult", 
    "_ExpiredPromiseResult", 
    "_FulfilledPromiseResult", 
    "_Future", 
    "_Promise", 
    "_g_alwaysReadyFuture", 
    "_logReachedMaxTicksToDelay", 
    "absolute_import", 
    "await_callback", 
    "await_deferred", 
    "delay", 
    "delayWhileTickPending", 
    "delayable", 
    "deque", 
    "distributeLoopOverTicks", 
    "distributeLoopOverTicks2", 
    "division", 
    "forwardAsFuture", 
    "isWgAsync", 
    "isgeneratorfunction", 
    "partial", 
    "post", 
    "prepare", 
    "raise_", 
    "resignTickIfRequired", 
    "safeCancelCallback", 
    "sys", 
    "time", 
    "weakref", 
    "wg_async", 
    "wg_await", 
    "wg_return", 
    "wraps", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.AsyncObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cancel", 
    "_register_cancel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncObject._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncObject"
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncObject._register_cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncObject"
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_cancel", 
    "dequeue", 
    "destroy", 
    "enqueue", 
    "throw"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncQueue._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncQueue"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncQueue.dequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncQueue"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncQueue.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncQueue"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncQueue.enqueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncQueue"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncQueue.throw

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncQueue"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### wg_async.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncScope"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### wg_async.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncScope"
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncSemaphore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncSemaphore._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncSemaphore.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables

### wg_async.AsyncSemaphore.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncSemaphore"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### wg_async.AsyncSemaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables

### wg_async.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### wg_async.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### wg_async.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### wg_async.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### wg_async.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### wg_async.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.LOG_DEBUG_DEV_NICE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async._AlwaysReadyFuture

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AlwaysReadyFuture__result", 
    "then"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._AlwaysReadyFuture.then

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._AlwaysReadyFuture"
}

**Additional Topics:** Equipment and Consumables

### wg_async._AsyncExecutor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AsyncExecutor__gen", 
    "_AsyncExecutor__promise", 
    "_AsyncExecutor__resume", 
    "_AsyncExecutor__step", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._AsyncExecutor._AsyncExecutor__resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._AsyncExecutor"
}

**Additional Topics:** Equipment and Consumables

### wg_async._AsyncExecutor._AsyncExecutor__step

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, next, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._AsyncExecutor"
}

**Additional Topics:** Equipment and Consumables

### wg_async._AsyncExecutor.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._AsyncExecutor"
}

**Additional Topics:** Equipment and Consumables

### wg_async._BrokenPromiseResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BrokenPromiseResult__context", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._BrokenPromiseResult.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._BrokenPromiseResult"
}

**Additional Topics:** Equipment and Consumables

### wg_async._ExpiredPromiseResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._ExpiredPromiseResult.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._ExpiredPromiseResult"
}

**Additional Topics:** Equipment and Consumables

### wg_async._FulfilledPromiseResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FulfilledPromiseResult__exc_info", 
    "_FulfilledPromiseResult__value", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._FulfilledPromiseResult.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._FulfilledPromiseResult"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_Future__callback", 
    "_Future__callback_set", 
    "_Future__cancel_timeout", 
    "_Future__expire", 
    "_Future__promise", 
    "_Future__result", 
    "_Future__result_set", 
    "_Future__timerID", 
    "_confirm_cancel", 
    "cancel", 
    "set_result", 
    "set_timeout", 
    "then"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future._Future__cancel_timeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async._Future._Future__expire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future._confirm_cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future.set_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Future.set_timeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async._Future.then

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Future"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Promise

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_Promise__cancel", 
    "_Promise__cancelled", 
    "_Promise__context", 
    "_Promise__exc_info", 
    "_Promise__future", 
    "_Promise__future_set", 
    "_Promise__value", 
    "_Promise__value_set", 
    "cancel", 
    "get_future", 
    "set_cancel_handler", 
    "set_exception", 
    "set_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async._Promise.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Promise"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Promise.get_future

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Promise"
}

**Additional Topics:** Equipment and Consumables

### wg_async._Promise.set_cancel_handler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Promise"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async._Promise.set_exception

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Promise"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### wg_async._Promise.set_value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async._Promise"
}

**Additional Topics:** Equipment and Consumables

### wg_async._logReachedMaxTicksToDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (logID, maxTicksToDelay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables

### wg_async.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.await_deferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.delay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async.delayWhileTickPending

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables

### wg_async.delayable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxTicksToDelay=1, timeout=0.105, minTimeout=0.1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "wg_async.deque"
}

**Additional Topics:** Equipment and Consumables

### wg_async.distributeLoopOverTicks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async.distributeLoopOverTicks2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.isWgAsync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.isgeneratorfunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### wg_async.post

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.prepare

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.raise_

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.resignTickIfRequired

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeout=0.101)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### wg_async.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### wg_async.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.wg_return

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### wg_async.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- wg_async.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.extend (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.appendleft (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.popleft (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.pop (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.remove (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.append (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.reverse (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.count (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.rotate (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.clear (Runtime class dictionary)
- wg_async.deque - **DECLARES_METHOD** -> wg_async.deque.extendleft (Runtime class dictionary)
- wg_async.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._AlwaysReadyFuture - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._AlwaysReadyFuture - **DECLARES_METHOD** -> wg_async._AlwaysReadyFuture.then (Runtime class dictionary)
- wg_async._ExpiredPromiseResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._ExpiredPromiseResult - **DECLARES_METHOD** -> wg_async._ExpiredPromiseResult.get (Runtime class dictionary)
- wg_async._BrokenPromiseResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._BrokenPromiseResult - **DECLARES_METHOD** -> wg_async._BrokenPromiseResult.get (Runtime class dictionary)
- wg_async.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- wg_async.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- wg_async.AsyncObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async.AsyncObject - **DECLARES_METHOD** -> wg_async.AsyncObject._cancel (Runtime class dictionary)
- wg_async.AsyncObject - **DECLARES_METHOD** -> wg_async.AsyncObject._register_cancel (Runtime class dictionary)
- wg_async - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- wg_async.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- wg_async.AsyncQueue - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- wg_async.AsyncQueue - **DECLARES_METHOD** -> wg_async.AsyncQueue.enqueue (Runtime class dictionary)
- wg_async.AsyncQueue - **DECLARES_METHOD** -> wg_async.AsyncQueue._cancel (Runtime class dictionary)
- wg_async.AsyncQueue - **DECLARES_METHOD** -> wg_async.AsyncQueue.destroy (Runtime class dictionary)
- wg_async.AsyncQueue - **DECLARES_METHOD** -> wg_async.AsyncQueue.dequeue (Runtime class dictionary)
- wg_async.AsyncQueue - **DECLARES_METHOD** -> wg_async.AsyncQueue.throw (Runtime class dictionary)
- wg_async.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent.set (Runtime class dictionary)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent.clear (Runtime class dictionary)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent._cancel (Runtime class dictionary)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent.is_set (Runtime class dictionary)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent.destroy (Runtime class dictionary)
- wg_async.AsyncEvent - **DECLARES_METHOD** -> wg_async.AsyncEvent.wait (Runtime class dictionary)
- wg_async.AsyncSemaphore - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- wg_async.AsyncSemaphore - **DECLARES_METHOD** -> wg_async.AsyncSemaphore._cancel (Runtime class dictionary)
- wg_async.AsyncSemaphore - **DECLARES_METHOD** -> wg_async.AsyncSemaphore.release (Runtime class dictionary)
- wg_async.AsyncSemaphore - **DECLARES_METHOD** -> wg_async.AsyncSemaphore.destroy (Runtime class dictionary)
- wg_async.AsyncSemaphore - **DECLARES_METHOD** -> wg_async.AsyncSemaphore.acquire (Runtime class dictionary)
- wg_async._FulfilledPromiseResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._FulfilledPromiseResult - **DECLARES_METHOD** -> wg_async._FulfilledPromiseResult.get (Runtime class dictionary)
- wg_async._AsyncExecutor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._AsyncExecutor - **DECLARES_METHOD** -> wg_async._AsyncExecutor.start (Runtime class dictionary)
- wg_async._AsyncExecutor - **DECLARES_METHOD** -> wg_async._AsyncExecutor._AsyncExecutor__resume (Runtime class dictionary)
- wg_async._AsyncExecutor - **DECLARES_METHOD** -> wg_async._AsyncExecutor._AsyncExecutor__step (Runtime class dictionary)
- wg_async - **IMPORTS** -> sys (Runtime module namespace reference)
- wg_async.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async.AsyncScope - **DECLARES_METHOD** -> wg_async.AsyncScope.destroy (Runtime class dictionary)
- wg_async.AsyncScope - **DECLARES_METHOD** -> wg_async.AsyncScope.registerObject (Runtime class dictionary)
- wg_async._Future - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future.then (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future._Future__cancel_timeout (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future._confirm_cancel (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future.set_result (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future._Future__expire (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future.cancel (Runtime class dictionary)
- wg_async._Future - **DECLARES_METHOD** -> wg_async._Future.set_timeout (Runtime class dictionary)
- wg_async.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- wg_async - **IMPORTS** -> weakref (Runtime module namespace reference)
- wg_async._Promise - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wg_async._Promise - **DECLARES_METHOD** -> wg_async._Promise.set_exception (Runtime class dictionary)
- wg_async._Promise - **DECLARES_METHOD** -> wg_async._Promise.set_cancel_handler (Runtime class dictionary)
- wg_async._Promise - **DECLARES_METHOD** -> wg_async._Promise.get_future (Runtime class dictionary)
- wg_async._Promise - **DECLARES_METHOD** -> wg_async._Promise.cancel (Runtime class dictionary)
- wg_async._Promise - **DECLARES_METHOD** -> wg_async._Promise.set_value (Runtime class dictionary)
- wg_async - **IMPORTS** -> time (Runtime module namespace reference)