# gui.clans.stronghold_event_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.stronghold_event_requester
- **Objects:** 42
- **Updated:** 2026-12-02 11:04:51

## Objects

### gui.clans.stronghold_event_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/stronghold_event_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "Event", 
    "FrozenVehiclesConstants", 
    "FrozenVehiclesRequester", 
    "IReactiveCommunicationService", 
    "Subscription", 
    "_logger", 
    "defaultdict", 
    "dependency", 
    "g_clanCache", 
    "getStrongholdEventEnabled", 
    "json", 
    "logging", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_VEHICLES_FROZEN", 
    "E_SPARE_PARTS_CHANGED", 
    "E_VEHICLE_FREEZE", 
    "E_VEHICLE_FREEZE_ALL", 
    "E_VEHICLE_UNFREEZE", 
    "E_VEHICLE_UNFREEZE_ALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_FrozenVehiclesRequester__RCService", 
    "_FrozenVehiclesRequester__cache", 
    "_FrozenVehiclesRequester__clearSubscription", 
    "_FrozenVehiclesRequester__defaultCache", 
    "_FrozenVehiclesRequester__eventsManager", 
    "_FrozenVehiclesRequester__getChannelName", 
    "_FrozenVehiclesRequester__isStarted", 
    "_FrozenVehiclesRequester__onClosed", 
    "_FrozenVehiclesRequester__subscribe", 
    "_FrozenVehiclesRequester__subscription", 
    "_onMessage", 
    "canStart", 
    "getCache", 
    "getFrozenVehicles", 
    "getSparePartsBalance", 
    "getUnfreezePrice", 
    "isCacheEmpty", 
    "isStarted", 
    "onUpdated", 
    "removeFromFrozenVehicle", 
    "setInitialDataAndStart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._onMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.canStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getSparePartsBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getUnfreezePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isCacheEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.removeFromFrozenVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerSpaID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.setInitialDataAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.stronghold_event_requester.Subscription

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.Subscription.channel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.Subscription"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.Subscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.Subscription"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.stronghold_event_requester.defaultdict"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.stronghold_event_requester.getStrongholdEventEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.clans.stronghold_event_requester.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.stronghold_event_requester.defaultdict - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.defaultdict.copy (Runtime class dictionary)
- gui.clans.stronghold_event_requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.stronghold_event_requester - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.clans.stronghold_event_requester - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.clans.stronghold_event_requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.stronghold_event_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.stronghold_event_requester - **IMPORTS** -> json (Runtime module namespace reference)
- gui.clans.stronghold_event_requester - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.clans.stronghold_event_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.setInitialDataAndStart (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.stop (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_PROPERTY** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.canStart (Runtime property descriptor)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getFrozenVehicles (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getCache (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._onMessage (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isCacheEmpty (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.removeFromFrozenVehicle (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_PROPERTY** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isStarted (Runtime property descriptor)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getUnfreezePrice (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.start (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getSparePartsBalance (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_PROPERTY** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.Subscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.Subscription - **DECLARES_PROPERTY** -> gui.clans.stronghold_event_requester.Subscription.channel (Runtime property descriptor)
- gui.clans.stronghold_event_requester.Subscription - **DECLARES_METHOD** -> gui.clans.stronghold_event_requester.Subscription.clear (Runtime class dictionary)