# messenger.proto.bw_chat2.search_processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.search_processor
- **Objects:** 27
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.bw_chat2.search_processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/search_processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "LOG_WARNING", 
    "PROTO_TYPE", 
    "SearchProcessor", 
    "SearchUsersProcessor", 
    "absolute_import", 
    "checkAccountName", 
    "errors", 
    "g_messengerEvents", 
    "limits", 
    "proto_getter"
  ]
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.PROTO_TYPE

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

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor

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

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor._invokeHandlerMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor._makeRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchTokenComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchProcessor.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SearchUsersProcessor__um_onSearchTokenComplete", 
    "_SearchUsersProcessor__um_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.find

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.checkAccountName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.proto_getter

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

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.search_processor.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.search_processor.proto_getter"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

## Relationships

- messenger.proto.bw_chat2.search_processor - **IMPORTS** -> messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2.search_processor - **IMPORTS** -> messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **INHERITS** -> messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.proto_getter - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.proto_getter.get (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **INHERITS** -> messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.init (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.find (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)