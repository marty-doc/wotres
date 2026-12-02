# resource_well.gui.feature.number_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/resource_well.gui.feature.number_requester
- **Objects:** 59
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.feature.number_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/feature/number_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AsyncSemaphore", 
    "BrokenPromiseError", 
    "Event", 
    "IReactiveCommunicationService", 
    "ResourceWellNumberRequester", 
    "Subscription", 
    "_NO_VEHICLES_VALUE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getNumberChannelName", 
    "json", 
    "logging", 
    "str", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.AsyncSemaphore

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.AsyncSemaphore._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.AsyncSemaphore.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.AsyncSemaphore.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.AsyncSemaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.BrokenPromiseError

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.IReactiveCommunicationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ResourceWellNumberRequester__getChannelName", 
    "_ResourceWellNumberRequester__onClosed", 
    "_ResourceWellNumberRequester__onMessage", 
    "_ResourceWellNumberRequester__reactiveCommunication", 
    "_ResourceWellNumberRequester__subscribe", 
    "_ResourceWellNumberRequester__unsubscribe", 
    "clear", 
    "getGivenValues", 
    "getRemainingValues", 
    "getValuesLeft", 
    "isActive", 
    "isDataAvailable", 
    "setInitialValues", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getGivenValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getRemainingValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getValuesLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isDataAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.setInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.Subscription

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.Subscription.channel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.Subscription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.Subscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.Subscription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester._NO_VEHICLES_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### resource_well.gui.feature.number_requester.getNumberChannelName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.number_requester.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### resource_well.gui.feature.number_requester.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

## Relationships

- resource_well.gui.feature.number_requester - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.gui.feature.number_requester.AsyncSemaphore - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- resource_well.gui.feature.number_requester.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.AsyncSemaphore._cancel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.AsyncSemaphore.release (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.AsyncSemaphore.destroy (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.AsyncSemaphore.acquire (Runtime class dictionary)
- resource_well.gui.feature.number_requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.feature.number_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.feature.number_requester - **IMPORTS** -> json (Runtime module namespace reference)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isDataAvailable (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getRemainingValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.stop (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_PROPERTY** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isActive (Runtime property descriptor)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getValuesLeft (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.clear (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getGivenValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.setInitialValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.ResourceWellNumberRequester.start (Runtime class dictionary)
- resource_well.gui.feature.number_requester.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- resource_well.gui.feature.number_requester.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.rpartition (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.endswith (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.splitlines (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.find (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.index (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.isprintable (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.format_map (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.rsplit (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.decode (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.split (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.encode (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.translate (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.startswith (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.replace (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.join (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.partition (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.rfind (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.maketrans (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.str.isidentifier (Runtime class dictionary)
- resource_well.gui.feature.number_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_PROPERTY** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- resource_well.gui.feature.number_requester.Event - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.Event.clear (Runtime class dictionary)
- resource_well.gui.feature.number_requester.Subscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.number_requester.Subscription - **DECLARES_PROPERTY** -> resource_well.gui.feature.number_requester.Subscription.channel (Runtime property descriptor)
- resource_well.gui.feature.number_requester.Subscription - **DECLARES_METHOD** -> resource_well.gui.feature.number_requester.Subscription.clear (Runtime class dictionary)