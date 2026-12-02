# gui.veh_post_progression.models.iterators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.veh_post_progression.models.iterators
- **Objects:** 17
- **Updated:** 2026-12-02 11:17:45

## Objects

### gui.veh_post_progression.models.iterators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/iterators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "OrderedStepsIterator", 
    "UnorederdStepsIterator", 
    "deque", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.OrderedStepsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OrderedStepsIterator__fifo", 
    "_OrderedStepsIterator__visited", 
    "_getOrderedUnlocks", 
    "next"
  ], 
  "bases": [
    "gui.veh_post_progression.models.iterators.UnorederdStepsIterator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.OrderedStepsIterator._getOrderedUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.OrderedStepsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.OrderedStepsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.OrderedStepsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.UnorederdStepsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_postProgression", 
    "_tree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.iterators.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.iterators.deque"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.models.iterators.UnorederdStepsIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.iterators.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.extend (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.appendleft (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.popleft (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.pop (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.remove (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.append (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.reverse (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.count (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.rotate (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.clear (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.deque - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.deque.extendleft (Runtime class dictionary)
- gui.veh_post_progression.models.iterators - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.models.iterators.OrderedStepsIterator - **INHERITS** -> gui.veh_post_progression.models.iterators.UnorederdStepsIterator (Runtime class __bases__)
- gui.veh_post_progression.models.iterators.OrderedStepsIterator - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.OrderedStepsIterator._getOrderedUnlocks (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.OrderedStepsIterator - **DECLARES_METHOD** -> gui.veh_post_progression.models.iterators.OrderedStepsIterator.next (Runtime class dictionary)