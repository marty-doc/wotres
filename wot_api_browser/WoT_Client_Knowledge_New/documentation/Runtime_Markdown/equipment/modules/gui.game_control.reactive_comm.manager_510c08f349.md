# gui.game_control.reactive_comm.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm.manager
- **Objects:** 39
- **Updated:** 2026-12-02 11:05:27

## Objects

### gui.game_control.reactive_comm.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "ChannelsManager", 
    "_ce", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "deque", 
    "lfilter", 
    "logging", 
    "packer", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "websocket", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_ChannelsManager__callbackIDs", 
    "_ChannelsManager__cancelUnsubscribeCallback", 
    "_ChannelsManager__channels", 
    "_ChannelsManager__cids", 
    "_ChannelsManager__client", 
    "_ChannelsManager__eventsSender", 
    "_ChannelsManager__handleMessageReceived", 
    "_ChannelsManager__handleStatusReceived", 
    "_ChannelsManager__onWebsocketClosed", 
    "_ChannelsManager__onWebsocketMessage", 
    "_ChannelsManager__onWebsocketOpened", 
    "_ChannelsManager__pending", 
    "_ChannelsManager__setUnsubscribeCallback", 
    "_ChannelsManager__tryToCreateClient", 
    "_ChannelsManager__tryToDestroyClient", 
    "_ChannelsManager__tryToTriggerEvents", 
    "_ChannelsManager__tryToTriggerEventsByChannel", 
    "_ChannelsManager__url", 
    "client", 
    "destroy", 
    "flush", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessage", 
    "migrate", 
    "subscribe", 
    "unsubscribe", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleStatusReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToCreateClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToDestroyClient

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.getLastMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.migrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.manager.ChannelsManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.reactive_comm.manager.deque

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

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.manager.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.manager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm.manager.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.extend (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.appendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.popleft (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.pop (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.remove (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.append (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.reverse (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.count (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.rotate (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.deque.extendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager.ChannelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.manager.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.manager.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> websocket (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> gui.game_control.reactive_comm.channel (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)