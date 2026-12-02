# gui.shared.utils.listeners_collection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.listeners_collection
- **Objects:** 17
- **Updated:** 2026-12-02 11:17:24

## Objects

### gui.shared.utils.listeners_collection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/listeners_collection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IListenersCollection", 
    "ListenersCollection", 
    "_logger", 
    "absolute_import", 
    "itertools", 
    "logging"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.IListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addMutualListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.IListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.IListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.IListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection._invokeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection._setListenerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listenerClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.hasListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection.ListenersCollection.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.listeners_collection._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

## Relationships

- gui.shared.utils.listeners_collection.IListenersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.listeners_collection.IListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.IListenersCollection.addListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.IListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.IListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.IListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.IListenersCollection.removeListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.listeners_collection - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.shared.utils.listeners_collection - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.listeners_collection.ListenersCollection - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.addListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.suspend (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.resume (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.clear (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.hasListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection - **DECLARES_METHOD** -> gui.shared.utils.listeners_collection.ListenersCollection.removeListener (Runtime class dictionary)