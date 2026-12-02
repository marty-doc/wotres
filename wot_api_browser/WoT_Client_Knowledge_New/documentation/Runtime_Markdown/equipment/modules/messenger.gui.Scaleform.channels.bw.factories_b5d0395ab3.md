# messenger.gui.Scaleform.channels.bw.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw.factories
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels.bw.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw/factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ChannelsStorage", 
    "IControllerFactory", 
    "LAZY_CHANNEL", 
    "LobbyControllersFactory", 
    "MessengerStorageDescriptor", 
    "absolute_import", 
    "find_criteria", 
    "lobby_controllers"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage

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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory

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

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory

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

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.gui.Scaleform.channels.bw.factories - **IMPORTS** -> messenger.gui.Scaleform.channels.bw.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories - **IMPORTS** -> messenger.proto.bw.find_criteria (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.factory (Runtime class dictionary)