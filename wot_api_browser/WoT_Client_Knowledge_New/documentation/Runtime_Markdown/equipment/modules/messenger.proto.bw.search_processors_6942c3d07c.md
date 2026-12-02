# messenger.proto.bw.search_processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.search_processors
- **Objects:** 30
- **Updated:** 2026-12-02 11:21:55

## Objects

### messenger.proto.bw.search_processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/search_processors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CHANNEL_SEARCH_RESULTS_LIMIT", 
    "PROTO_TYPE", 
    "SearchChannelsProcessor", 
    "SearchProcessor", 
    "SoftException", 
    "absolute_import", 
    "chat_shared", 
    "cooldown", 
    "proto_getter"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.CHANNEL_SEARCH_RESULTS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SearchChannelsProcessor__cm_onChannelExcludeFromSearch", 
    "_SearchChannelsProcessor__cm_onSearchTokenComplete", 
    "_SearchChannelsProcessor__cm_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getChatCommand", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "isInCooldown", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, actionResponse, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchChannelsProcessor.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_invokeHandlerMethod", 
    "_makeRequestID", 
    "_onExcludeFromSearch", 
    "_onSearchFailed", 
    "_onSearchTokenComplete", 
    "addHandler", 
    "find", 
    "fini", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "removeHandler"
  ], 
  "bases": [
    "messenger.proto.interfaces.ISearchProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor._invokeHandlerMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor._makeRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor._onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor._onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor._onSearchTokenComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.getSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SearchProcessor.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.SoftException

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

**Additional Topics:** Logging and Diagnostics, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.search_processors.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.search_processors.proto_getter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

## Relationships

- messenger.proto.bw.search_processors.SearchProcessor - **INHERITS** -> messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **INHERITS** -> messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.getChatCommand (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.find (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.fini (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.init (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor.isInCooldown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed (Runtime class dictionary)
- messenger.proto.bw.search_processors - **IMPORTS** -> messenger.proto.bw.cooldown (Runtime module namespace reference)
- messenger.proto.bw.search_processors.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.search_processors.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.bw.search_processors.proto_getter - **DECLARES_METHOD** -> messenger.proto.bw.search_processors.proto_getter.get (Runtime class dictionary)
- messenger.proto.bw.search_processors - **IMPORTS** -> chat_shared (Runtime module namespace reference)
- messenger.proto.bw.search_processors.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)