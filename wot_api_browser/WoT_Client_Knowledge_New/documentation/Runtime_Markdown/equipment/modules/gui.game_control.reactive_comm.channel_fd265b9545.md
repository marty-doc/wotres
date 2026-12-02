# gui.game_control.reactive_comm.channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm.channel
- **Objects:** 42
- **Updated:** 2026-12-02 11:05:27

## Objects

### gui.game_control.reactive_comm.channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "Channel", 
    "ChannelsEventsSender", 
    "Event", 
    "Subscription", 
    "SubscriptionStatus", 
    "_channelRegExp", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "deque", 
    "isChannelNameValid", 
    "logging", 
    "packer", 
    "re", 
    "typing", 
    "websocket", 
    "zlib"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_Channel__clearSubscriptions", 
    "_Channel__clientStatus", 
    "_Channel__eventsSender", 
    "_Channel__messages", 
    "_Channel__name", 
    "_Channel__serverStatus", 
    "_Channel__subscriptions", 
    "_Channel__tryDecompressZip", 
    "addMessage", 
    "addSubscription", 
    "clear", 
    "close", 
    "getLastMessage", 
    "hasSubscription", 
    "isSubscribed", 
    "lastMessage", 
    "messages", 
    "name", 
    "removeSubscription", 
    "setStatus", 
    "status", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel._Channel__clearSubscriptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel._Channel__tryDecompressZip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.addSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.getLastMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.hasSubscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.Channel.lastMessage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.removeSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Channel.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.Channel.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.ChannelsEventsSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.ChannelsEventsSender.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.ChannelsEventsSender"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.Subscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Subscription__channel", 
    "_Subscription__em", 
    "channel", 
    "clear", 
    "onClosed", 
    "onMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Subscription.channel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Subscription"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.Subscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.Subscription"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.SubscriptionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SubscriptionStatus__clientStatus", 
    "_SubscriptionStatus__serverStatus", 
    "client", 
    "isSubscribed", 
    "server"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.SubscriptionStatus.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.channel.SubscriptionStatus.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.channel.SubscriptionStatus.server

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.channel._logger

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

### gui.game_control.reactive_comm.channel.deque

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

### gui.game_control.reactive_comm.channel.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.channel.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.channel.isChannelNameValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm.channel.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.extend (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.appendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.popleft (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.pop (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.remove (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.append (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.reverse (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.count (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.rotate (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.deque.extendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.SubscriptionStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> websocket (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel.ChannelsEventsSender - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.ChannelsEventsSender - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.ChannelsEventsSender.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> zlib (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> re (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel.Channel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.status (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.removeSubscription (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.addSubscription (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.lastMessage (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.close (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.addMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel._Channel__tryDecompressZip (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.hasSubscription (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.name (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Channel.messages (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.setStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel._Channel__clearSubscriptions (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Channel.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel - **IMPORTS** -> gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel.Subscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.Subscription - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.channel.Subscription.channel (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Subscription - **DECLARES_METHOD** -> gui.game_control.reactive_comm.channel.Subscription.clear (Runtime class dictionary)