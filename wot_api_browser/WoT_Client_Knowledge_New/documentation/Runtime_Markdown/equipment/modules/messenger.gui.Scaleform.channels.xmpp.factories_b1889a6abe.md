# messenger.gui.Scaleform.channels.xmpp.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.xmpp.factories
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.channels.xmpp.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/xmpp/factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ChannelsStorage", 
    "IControllerFactory", 
    "LobbyControllersFactory", 
    "MESSAGE_TYPE", 
    "MessengerStorageDescriptor", 
    "absolute_import", 
    "find_criteria", 
    "lobby_controllers"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.gui.Scaleform.channels.xmpp.factories - **IMPORTS** -> messenger.gui.Scaleform.channels.xmpp.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories - **IMPORTS** -> messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.factory (Runtime class dictionary)