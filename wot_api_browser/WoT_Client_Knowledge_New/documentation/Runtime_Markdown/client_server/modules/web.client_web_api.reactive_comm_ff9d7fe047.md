# web.client_web_api.reactive_comm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.reactive_comm
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.client_web_api.reactive_comm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/reactive_comm/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "C2WHandler", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.reactive_comm.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.reactive_comm.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.reactive_comm.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.reactive_comm.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.reactive_comm.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.reactive_comm.IReactiveCommunicationService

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

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.client_web_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ReactiveCommunicationEventHandler__onChannelMessage", 
    "_ReactiveCommunicationEventHandler__onSubscriptionClosed", 
    "_ReactiveCommunicationEventHandler__service", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.reactive_comm.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.client_web_api.reactive_comm - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.fini (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.init (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **DECLARES_PROPERTY** -> web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.reactive_comm.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_PROPERTY** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService - **DECLARES_METHOD** -> web.client_web_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)