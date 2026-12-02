# gui.game_control.reactive_comm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm
- **Objects:** 54
- **Updated:** 2026-12-02 11:05:27

## Objects

### gui.game_control.reactive_comm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ChannelsManager", 
    "ReactiveCommunicationService", 
    "Subscription", 
    "SubscriptionClientStatus", 
    "SubscriptionCloseReason", 
    "SubscriptionServerStatus", 
    "SubscriptionStatus", 
    "absolute_import", 
    "channel", 
    "constants", 
    "isChannelNameValid", 
    "manager", 
    "packer", 
    "service"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager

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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleStatusReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToCreateClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToDestroyClient

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.ChannelsManager.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.ChannelsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.game_control.reactive_comm.ChannelsManager.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager.getLastMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager.migrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ChannelsManager.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.ChannelsManager.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.ChannelsManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.ReactiveCommunicationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReactiveCommunicationService__addListeners", 
    "_ReactiveCommunicationService__clear", 
    "_ReactiveCommunicationService__lobbyContext", 
    "_ReactiveCommunicationService__onServerSettingsChanged", 
    "_ReactiveCommunicationService__removeListeners", 
    "_ReactiveCommunicationService__update", 
    "fini", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IReactiveCommunicationService", 
    "gui.game_control.reactive_comm.channel.ChannelsEventsSender"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.ReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.Subscription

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

### gui.game_control.reactive_comm.Subscription.channel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.Subscription"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.Subscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.Subscription"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.SubscriptionClientStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AlreadySubscribed", 
    "Disabled", 
    "InvalidObject", 
    "NameNotAllowed", 
    "NotExists", 
    "Subscribed", 
    "Subscribing", 
    "Unsubscribed", 
    "Unsubscribing", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionClientStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.SubscriptionClientStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionCloseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Cancel", 
    "Deleted", 
    "Request", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.SubscriptionCloseReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.SubscriptionCloseReason"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.SubscriptionServerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CachedMessage", 
    "ChannelDeleted", 
    "ChannelsLimit", 
    "NameNotAllowed", 
    "NoCachedMessage", 
    "NotExists", 
    "NotSubscribed", 
    "Subscribed", 
    "UnknownCommand", 
    "Unsubscribed", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "fromString"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionServerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionServerStatus.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionStatus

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

### gui.game_control.reactive_comm.SubscriptionStatus.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.SubscriptionStatus.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.SubscriptionStatus.server

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.isChannelNameValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm - **IMPORTS** -> gui.game_control.reactive_comm.service (Runtime module namespace reference)
- gui.game_control.reactive_comm - **IMPORTS** -> gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm.SubscriptionClientStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionClientStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.SubscriptionClientStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.SubscriptionStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.ChannelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IReactiveCommunicationService (Runtime class __bases__)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **INHERITS** -> gui.game_control.reactive_comm.channel.ChannelsEventsSender (Runtime class __bases__)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__addListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.fini (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.ReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.onLobbyStarted (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__update (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__clear (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.onDisconnected (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.ReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm - **IMPORTS** -> gui.game_control.reactive_comm.manager (Runtime module namespace reference)
- gui.game_control.reactive_comm - **IMPORTS** -> gui.game_control.reactive_comm.channel (Runtime module namespace reference)
- gui.game_control.reactive_comm.SubscriptionCloseReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionCloseReason - **DECLARES_METHOD** -> gui.game_control.reactive_comm.SubscriptionCloseReason._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.SubscriptionServerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.SubscriptionServerStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.SubscriptionServerStatus.fromString (Runtime class dictionary)
- gui.game_control.reactive_comm - **IMPORTS** -> gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm.Subscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.Subscription - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.Subscription.channel (Runtime property descriptor)
- gui.game_control.reactive_comm.Subscription - **DECLARES_METHOD** -> gui.game_control.reactive_comm.Subscription.clear (Runtime class dictionary)