# threading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/threading
- **Objects:** 109
- **Updated:** 2026-12-02 11:23:06

## Objects

### threading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/threading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BoundedSemaphore", 
    "Condition", 
    "Event", 
    "Lock", 
    "RLock", 
    "Semaphore", 
    "Thread", 
    "ThreadError", 
    "Timer", 
    "_BoundedSemaphore", 
    "_Condition", 
    "_DummyThread", 
    "_Event", 
    "_MainThread", 
    "_RLock", 
    "_Semaphore", 
    "_Timer", 
    "_VERBOSE", 
    "_Verbose", 
    "_active", 
    "_active_limbo_lock", 
    "_after_fork", 
    "_allocate_lock", 
    "_count", 
    "_counter", 
    "_deque", 
    "_enumerate", 
    "_format_exc", 
    "_get_ident", 
    "_limbo", 
    "_newname", 
    "_pickSomeNonDaemonThread", 
    "_profile_hook", 
    "_shutdown", 
    "_sleep", 
    "_start_new_thread", 
    "_sys", 
    "_test", 
    "_time", 
    "_trace_hook", 
    "activeCount", 
    "active_count", 
    "currentThread", 
    "current_thread", 
    "enumerate", 
    "local", 
    "setprofile", 
    "settrace", 
    "stack_size", 
    "warnings"
  ]
}

### threading.BoundedSemaphore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.Condition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.Event

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### threading.Lock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.RLock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.Semaphore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.Thread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading.Thread._Thread__bootstrap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__bootstrap_inner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__exc_clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### threading.Thread._Thread__exc_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

**Additional Topics:** Logging and Diagnostics

### threading.Thread._Thread__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._block

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "threading.Thread"
}

### threading.Thread._reset_internal_locks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._set_daemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread._set_ident

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.daemon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "threading.Thread"
}

### threading.Thread.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.ident

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "threading.Thread"
}

### threading.Thread.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.isDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.is_alive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "threading.Thread"
}

### threading.Thread.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.setDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, daemonic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.Thread.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading.Thread"
}

### threading.ThreadError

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

### threading.Timer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

### threading._BoundedSemaphore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "release"
  ], 
  "bases": [
    "threading._Semaphore"
  ]
}

### threading._BoundedSemaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._BoundedSemaphore"
}

### threading._Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_acquire_restore", 
    "_is_owned", 
    "_release_save", 
    "notify", 
    "notifyAll", 
    "notify_all", 
    "wait"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._Condition._acquire_restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

**Additional Topics:** Store and Purchases

### threading._Condition._is_owned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

### threading._Condition._release_save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

### threading._Condition.notify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

**Additional Topics:** Events and Handlers

### threading._Condition.notifyAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

**Additional Topics:** Events and Handlers

### threading._Condition.notify_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

**Additional Topics:** Events and Handlers

### threading._Condition.wait

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Condition"
}

### threading._DummyThread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_set_daemon", 
    "join"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### threading._DummyThread._set_daemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._DummyThread"
}

### threading._DummyThread.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._DummyThread"
}

### threading._Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reset_internal_locks", 
    "clear", 
    "isSet", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

**Additional Topics:** Events and Handlers

### threading._Event._reset_internal_locks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._Event.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._Event.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._Event.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._Event.wait

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Event"
}

**Additional Topics:** Events and Handlers

### threading._MainThread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_exitfunc", 
    "_finalize", 
    "_set_daemon"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### threading._MainThread._exitfunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._MainThread"
}

### threading._MainThread._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._MainThread"
}

### threading._MainThread._set_daemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._MainThread"
}

### threading._RLock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_acquire_restore", 
    "_is_owned", 
    "_release_save", 
    "acquire", 
    "release"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._RLock._acquire_restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count_owner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._RLock"
}

**Additional Topics:** Store and Purchases

### threading._RLock._is_owned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._RLock"
}

### threading._RLock._release_save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._RLock"
}

### threading._RLock.acquire

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._RLock"
}

### threading._RLock.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._RLock"
}

### threading._Semaphore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "acquire", 
    "release"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._Semaphore.acquire

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Semaphore"
}

### threading._Semaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Semaphore"
}

### threading._Timer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "cancel", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

**Additional Topics:** Timers and Scheduling

### threading._Timer.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Timer"
}

**Additional Topics:** Timers and Scheduling

### threading._Timer.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Timer"
}

**Additional Topics:** Timers and Scheduling

### threading._VERBOSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### threading._Verbose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_note"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading._Verbose._note

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._Verbose"
}

### threading._after_fork

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._allocate_lock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._count

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading._count.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._count"
}

### threading._counter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### threading._deque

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

### threading._deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "threading._deque"
}

### threading._enumerate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._format_exc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._get_ident

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

get_ident() -> integer

Return a non-zero integer that uniquely identifies the current thread
amongst other threads that exist simultaneously.
This may be used to identify per-thread resources.
Even though on some platforms threads identities may appear to be
allocated consecutive numbers starting at 1, this behavior should not
be relied upon, and the number should be seen purely as a magic cookie.
A thread's identity may be reused for another thread after it exits.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, BigWorld Engine, Entities and Components, Platform and System Integration

### threading._newname

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (template=Thread-%d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._pickSomeNonDaemonThread

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._profile_hook

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### threading._shutdown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._sleep

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

### threading._start_new_thread

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

start_new_thread(function, args[, kwargs])
(start_new() is an obsolete synonym)

Start a new thread and return its identifier.  The thread will call the
function with positional arguments from the tuple args and keyword arguments
taken from the optional dictionary kwargs.  The thread exits when the
function returns; the return value is ignored.  The thread will also exit
when the function raises an unhandled exception; a stack trace will be
printed unless the exception is SystemExit.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Platform and System Integration

### threading._test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading._time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### threading._trace_hook

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### threading.activeCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.active_count

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.currentThread

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.current_thread

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.enumerate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.local

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Thread-local data

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading.setprofile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.settrace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### threading.stack_size

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

stack_size([size]) -> size

Return the thread stack size used when creating new threads.  The
optional size argument specifies the stack size (in bytes) to be used
for subsequently created threads, and must be 0 (use platform or
configured default) or a positive integer value of at least 32,768 (32k).
If changing the thread stack size is unsupported, a ThreadError
exception is raised.  If the specified size is invalid, a ValueError
exception is raised, and the stack size is unmodified.  32k bytes
 currently the minimum supported stack size value to guarantee
sufficient stack space for the interpreter itself.

Note that some platforms may have particular restrictions on values for
the stack size, such as requiring a minimum stack size larger than 32kB or
requiring allocation in multiples of the system memory page size
- platform documentation should be referred to for more information
(4kB pages are common; using multiples of 4096 for the stack size is
the suggested approach in the absence of more specific information).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Logging and Diagnostics, Resources and Configuration

## Relationships

- threading._BoundedSemaphore - **INHERITS** -> threading._Semaphore (Runtime class __bases__)
- threading._BoundedSemaphore - **DECLARES_METHOD** -> threading._BoundedSemaphore.release (Runtime class dictionary)
- threading._Timer - **INHERITS** -> threading.Thread (Runtime class __bases__)
- threading._Timer - **DECLARES_METHOD** -> threading._Timer.run (Runtime class dictionary)
- threading._Timer - **DECLARES_METHOD** -> threading._Timer.cancel (Runtime class dictionary)
- threading._deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- threading._deque - **DECLARES_METHOD** -> threading._deque.extend (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.appendleft (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.popleft (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.pop (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.remove (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.append (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.reverse (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.count (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.rotate (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.clear (Runtime class dictionary)
- threading._deque - **DECLARES_METHOD** -> threading._deque.extendleft (Runtime class dictionary)
- threading.ThreadError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- threading._DummyThread - **INHERITS** -> threading.Thread (Runtime class __bases__)
- threading._DummyThread - **DECLARES_METHOD** -> threading._DummyThread.join (Runtime class dictionary)
- threading._DummyThread - **DECLARES_METHOD** -> threading._DummyThread._set_daemon (Runtime class dictionary)
- threading._Event - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- threading._Event - **DECLARES_METHOD** -> threading._Event.set (Runtime class dictionary)
- threading._Event - **DECLARES_METHOD** -> threading._Event.clear (Runtime class dictionary)
- threading._Event - **DECLARES_METHOD** -> threading._Event.is_set (Runtime class dictionary)
- threading._Event - **DECLARES_METHOD** -> threading._Event._reset_internal_locks (Runtime class dictionary)
- threading._Event - **DECLARES_METHOD** -> threading._Event.isSet (Runtime class dictionary)
- threading._Event - **DECLARES_METHOD** -> threading._Event.wait (Runtime class dictionary)
- threading._Condition - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition.notifyAll (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition._is_owned (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition._release_save (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition._acquire_restore (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition.notify (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition.notify_all (Runtime class dictionary)
- threading._Condition - **DECLARES_METHOD** -> threading._Condition.wait (Runtime class dictionary)
- threading._RLock - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- threading._RLock - **DECLARES_METHOD** -> threading._RLock.acquire (Runtime class dictionary)
- threading._RLock - **DECLARES_METHOD** -> threading._RLock._is_owned (Runtime class dictionary)
- threading._RLock - **DECLARES_METHOD** -> threading._RLock._release_save (Runtime class dictionary)
- threading._RLock - **DECLARES_METHOD** -> threading._RLock._acquire_restore (Runtime class dictionary)
- threading._RLock - **DECLARES_METHOD** -> threading._RLock.release (Runtime class dictionary)
- threading.local - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- threading._Verbose - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- threading._Verbose - **DECLARES_METHOD** -> threading._Verbose._note (Runtime class dictionary)
- threading.Thread - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.run (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.setName (Runtime class dictionary)
- threading.Thread - **DECLARES_PROPERTY** -> threading.Thread._block (Runtime property descriptor)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__bootstrap (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.setDaemon (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.isDaemon (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.isAlive (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__exc_clear (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._set_daemon (Runtime class dictionary)
- threading.Thread - **DECLARES_PROPERTY** -> threading.Thread.daemon (Runtime property descriptor)
- threading.Thread - **DECLARES_PROPERTY** -> threading.Thread.ident (Runtime property descriptor)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.join (Runtime class dictionary)
- threading.Thread - **DECLARES_PROPERTY** -> threading.Thread.name (Runtime property descriptor)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.start (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.getName (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._set_ident (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__exc_info (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__delete (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread.is_alive (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._reset_internal_locks (Runtime class dictionary)
- threading.Thread - **DECLARES_METHOD** -> threading.Thread._Thread__stop (Runtime class dictionary)
- threading - **IMPORTS** -> warnings (Runtime module namespace reference)
- threading._Semaphore - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- threading._Semaphore - **DECLARES_METHOD** -> threading._Semaphore.release (Runtime class dictionary)
- threading._Semaphore - **DECLARES_METHOD** -> threading._Semaphore.acquire (Runtime class dictionary)
- threading._count - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- threading._count - **DECLARES_METHOD** -> threading._count.next (Runtime class dictionary)
- threading._MainThread - **INHERITS** -> threading.Thread (Runtime class __bases__)
- threading._MainThread - **DECLARES_METHOD** -> threading._MainThread._finalize (Runtime class dictionary)
- threading._MainThread - **DECLARES_METHOD** -> threading._MainThread._set_daemon (Runtime class dictionary)
- threading._MainThread - **DECLARES_METHOD** -> threading._MainThread._exitfunc (Runtime class dictionary)
- threading - **IMPORTS** -> sys (Runtime module namespace reference)