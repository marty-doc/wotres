# web.web_client_api.reactive_comm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.reactive_comm
- **Objects:** 33
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.reactive_comm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/reactive_comm/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "Field", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationWebApi", 
    "Subscription", 
    "SubscriptionClientStatus", 
    "SubscriptionServerStatus", 
    "W2CSchema", 
    "_SubscriptionSchema", 
    "absolute_import", 
    "adisp", 
    "basestring", 
    "dependency", 
    "listvalues", 
    "w2c", 
    "w2capi", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.IReactiveCommunicationService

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ReactiveCommunicationWebApi__doSubscribe", 
    "_ReactiveCommunicationWebApi__onSubscriptionClosed", 
    "_ReactiveCommunicationWebApi__service", 
    "_finiSubscriptionsHandler", 
    "getHandlers", 
    "isSubscriptionAvailable", 
    "subscribe", 
    "unsubscribe", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__doSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__onSubscriptionClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._finiSubscriptionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.isSubscriptionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.reactive_comm.Subscription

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.Subscription.channel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.reactive_comm.Subscription"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.Subscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.Subscription"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.SubscriptionClientStatus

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.SubscriptionClientStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.SubscriptionClientStatus"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.SubscriptionServerStatus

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.SubscriptionServerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.SubscriptionServerStatus"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.SubscriptionServerStatus.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.reactive_comm.SubscriptionServerStatus"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm._SubscriptionSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "channel_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.reactive_comm.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.reactive_comm.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.reactive_comm - **IMPORTS** -> adisp (Runtime module namespace reference)
- web.web_client_api.reactive_comm.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.Field - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.Field.hasType (Runtime class dictionary)
- web.web_client_api.reactive_comm.Field - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.reactive_comm.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.reactive_comm - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.reactive_comm.SubscriptionClientStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.reactive_comm.SubscriptionClientStatus - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.SubscriptionClientStatus._member_type_ (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.isSubscriptionAvailable (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__onSubscriptionClosed (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._finiSubscriptionsHandler (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.subscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__doSubscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.unsubscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm - **IMPORTS** -> wg_async (Runtime module namespace reference)
- web.web_client_api.reactive_comm.SubscriptionServerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.reactive_comm.SubscriptionServerStatus - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.SubscriptionServerStatus._member_type_ (Runtime class dictionary)
- web.web_client_api.reactive_comm.SubscriptionServerStatus - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.SubscriptionServerStatus.fromString (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_PROPERTY** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm._SubscriptionSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.reactive_comm.Subscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.Subscription - **DECLARES_PROPERTY** -> web.web_client_api.reactive_comm.Subscription.channel (Runtime property descriptor)
- web.web_client_api.reactive_comm.Subscription - **DECLARES_METHOD** -> web.web_client_api.reactive_comm.Subscription.clear (Runtime class dictionary)