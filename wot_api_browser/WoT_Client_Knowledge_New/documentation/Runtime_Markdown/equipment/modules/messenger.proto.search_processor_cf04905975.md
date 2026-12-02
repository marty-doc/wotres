# messenger.proto.search_processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.search_processor
- **Objects:** 26
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.search_processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/search_processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "ISearchHandler", 
    "ISearchProcessor", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SearchProcessor", 
    "SoftException", 
    "absolute_import", 
    "weakref"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchHandler.onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchHandler.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchHandler.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addHandler", 
    "find", 
    "getSearchResultLimit", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchProcessor.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.ISearchProcessor.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor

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

### messenger.proto.search_processor.SearchProcessor._invokeHandlerMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor._makeRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor._onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor._onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor._onSearchTokenComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.getSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SearchProcessor.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.search_processor.SearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.search_processor.SoftException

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

## Relationships

- messenger.proto.search_processor.SearchProcessor - **INHERITS** -> messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.search_processor.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.proto.search_processor - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.proto.search_processor - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.search_processor.ISearchProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.search_processor.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchProcessor.find (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.search_processor.ISearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.search_processor.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)