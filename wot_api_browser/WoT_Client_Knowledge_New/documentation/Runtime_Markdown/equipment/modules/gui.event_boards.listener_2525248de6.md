# gui.event_boards.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.event_boards.listener
- **Objects:** 14
- **Updated:** 2026-12-02 11:05:03

## Objects

### gui.event_boards.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "IEventBoardsListener", 
    "ListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.IEventBoardsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.IEventBoardsListener.onUpdateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.IEventBoardsListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.listener.ListenersCollection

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

### gui.event_boards.listener.ListenersCollection._invokeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection._setListenerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listenerClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.hasListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.listener.ListenersCollection.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.event_boards.listener.IEventBoardsListener - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.event_boards.listener.IEventBoardsListener - **DECLARES_METHOD** -> gui.event_boards.listener.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.addListener (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.suspend (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.resume (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.clear (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.hasListener (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection - **DECLARES_METHOD** -> gui.event_boards.listener.ListenersCollection.removeListener (Runtime class dictionary)