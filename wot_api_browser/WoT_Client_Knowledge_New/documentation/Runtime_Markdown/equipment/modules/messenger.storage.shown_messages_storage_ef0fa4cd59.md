# messenger.storage.shown_messages_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage.shown_messages_storage
- **Objects:** 16
- **Updated:** 2026-12-02 11:22:04

## Objects

### messenger.storage.shown_messages_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/shown_messages_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ShownMessagesStorage", 
    "SimpleCachedStorage", 
    "absolute_import", 
    "listitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShownMessagesStorage__channelShownMessageIDs", 
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "getMessages", 
    "setMessages"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage.getMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.ShownMessagesStorage.setMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, messageIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "onRestoredFromCache", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage.makeRecordInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.SimpleCachedStorage.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.storage.shown_messages_storage.SimpleCachedStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.shown_messages_storage.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.storage.shown_messages_storage.ShownMessagesStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.shown_messages_storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.shown_messages_storage.SimpleCachedStorage._getCachedData (Runtime class dictionary)