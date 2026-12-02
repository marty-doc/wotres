# Queue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Queue
- **Objects:** 40
- **Updated:** 2026-12-02 10:57:02

## Objects

### Queue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Queue.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Empty", 
    "Full", 
    "LifoQueue", 
    "PriorityQueue", 
    "Queue", 
    "_threading", 
    "_time", 
    "deque", 
    "heapq"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Empty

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

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Full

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

**Additional Topics:** Matchmaker and Matchmaking

### Queue.LifoQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize"
  ], 
  "bases": [
    "Queue.Queue"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.LifoQueue._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.LifoQueue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.LifoQueue._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.LifoQueue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.PriorityQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize"
  ], 
  "bases": [
    "Queue.Queue"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.PriorityQueue._get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.PriorityQueue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.PriorityQueue._put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.PriorityQueue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize", 
    "empty", 
    "full", 
    "get", 
    "get_nowait", 
    "join", 
    "put", 
    "put_nowait", 
    "qsize", 
    "task_done"
  ], 
  "bases": []
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.get_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.put_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.qsize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.Queue.task_done

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue._time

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

**Additional Topics:** Matchmaker and Matchmaking, Platform and System Integration

### Queue.deque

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

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### Queue.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

## Relationships

- Queue.LifoQueue - **INHERITS** -> Queue.Queue (Runtime class __bases__)
- Queue.LifoQueue - **DECLARES_METHOD** -> Queue.LifoQueue._qsize (Runtime class dictionary)
- Queue.LifoQueue - **DECLARES_METHOD** -> Queue.LifoQueue._init (Runtime class dictionary)
- Queue.LifoQueue - **DECLARES_METHOD** -> Queue.LifoQueue._put (Runtime class dictionary)
- Queue.LifoQueue - **DECLARES_METHOD** -> Queue.LifoQueue._get (Runtime class dictionary)
- Queue.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.extend (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.appendleft (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.popleft (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.pop (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.remove (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.append (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.reverse (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.count (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.rotate (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.clear (Runtime class dictionary)
- Queue.deque - **DECLARES_METHOD** -> Queue.deque.extendleft (Runtime class dictionary)
- Queue - **IMPORTS** -> heapq (Runtime module namespace reference)
- Queue.Full - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- Queue - **IMPORTS** -> threading (Runtime module namespace reference)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.qsize (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.join (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.get_nowait (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue._put (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.get (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.task_done (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue._init (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue._get (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.full (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.empty (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.put_nowait (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue.put (Runtime class dictionary)
- Queue.Queue - **DECLARES_METHOD** -> Queue.Queue._qsize (Runtime class dictionary)
- Queue.PriorityQueue - **INHERITS** -> Queue.Queue (Runtime class __bases__)
- Queue.PriorityQueue - **DECLARES_METHOD** -> Queue.PriorityQueue._qsize (Runtime class dictionary)
- Queue.PriorityQueue - **DECLARES_METHOD** -> Queue.PriorityQueue._init (Runtime class dictionary)
- Queue.PriorityQueue - **DECLARES_METHOD** -> Queue.PriorityQueue._put (Runtime class dictionary)
- Queue.PriorityQueue - **DECLARES_METHOD** -> Queue.PriorityQueue._get (Runtime class dictionary)
- Queue.Empty - **INHERITS** -> exceptions.Exception (Runtime class __bases__)