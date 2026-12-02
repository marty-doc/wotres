# queue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/queue
- **Objects:** 40
- **Updated:** 2026-12-02 11:22:32

## Objects

### queue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/queue.pyc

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

### queue.Empty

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

### queue.Full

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

### queue.LifoQueue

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
    "queue.Queue"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.LifoQueue._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.LifoQueue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.LifoQueue._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.LifoQueue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.LifoQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.PriorityQueue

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
    "queue.Queue"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.PriorityQueue._get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.PriorityQueue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.PriorityQueue._put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.PriorityQueue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue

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

### queue.Queue._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.get_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.put_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.qsize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.Queue.task_done

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.Queue"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue._time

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

### queue.deque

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

### queue.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

### queue.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "queue.deque"
}

**Additional Topics:** Matchmaker and Matchmaking

## Relationships

- queue.LifoQueue - **INHERITS** -> queue.Queue (Runtime class __bases__)
- queue.LifoQueue - **DECLARES_METHOD** -> queue.LifoQueue._qsize (Runtime class dictionary)
- queue.LifoQueue - **DECLARES_METHOD** -> queue.LifoQueue._init (Runtime class dictionary)
- queue.LifoQueue - **DECLARES_METHOD** -> queue.LifoQueue._put (Runtime class dictionary)
- queue.LifoQueue - **DECLARES_METHOD** -> queue.LifoQueue._get (Runtime class dictionary)
- queue.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- queue.deque - **DECLARES_METHOD** -> queue.deque.extend (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.appendleft (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.popleft (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.pop (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.remove (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.append (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.reverse (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.count (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.rotate (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.clear (Runtime class dictionary)
- queue.deque - **DECLARES_METHOD** -> queue.deque.extendleft (Runtime class dictionary)
- queue - **IMPORTS** -> heapq (Runtime module namespace reference)
- queue.Full - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- queue - **IMPORTS** -> threading (Runtime module namespace reference)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.qsize (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.join (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.get_nowait (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue._put (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.get (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.task_done (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue._init (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue._get (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.full (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.empty (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.put_nowait (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue.put (Runtime class dictionary)
- queue.Queue - **DECLARES_METHOD** -> queue.Queue._qsize (Runtime class dictionary)
- queue.PriorityQueue - **INHERITS** -> queue.Queue (Runtime class __bases__)
- queue.PriorityQueue - **DECLARES_METHOD** -> queue.PriorityQueue._qsize (Runtime class dictionary)
- queue.PriorityQueue - **DECLARES_METHOD** -> queue.PriorityQueue._init (Runtime class dictionary)
- queue.PriorityQueue - **DECLARES_METHOD** -> queue.PriorityQueue._put (Runtime class dictionary)
- queue.PriorityQueue - **DECLARES_METHOD** -> queue.PriorityQueue._get (Runtime class dictionary)
- queue.Empty - **INHERITS** -> exceptions.Exception (Runtime class __bases__)