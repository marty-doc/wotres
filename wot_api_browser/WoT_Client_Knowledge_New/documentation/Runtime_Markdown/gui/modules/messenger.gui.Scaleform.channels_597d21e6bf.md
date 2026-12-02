# messenger.gui.Scaleform.channels

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels
- **Objects:** 46
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleControllers", 
    "ChannelsStorage", 
    "ControllersCollection", 
    "IControllersCollection", 
    "LAZY_CHANNEL", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LobbyControllers", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "absolute_import", 
    "bw", 
    "bw_chat2", 
    "chat_shared", 
    "g_messengerEvents", 
    "g_settings", 
    "layout", 
    "viewvalues", 
    "xmpp"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.BattleControllers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_initController"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.ControllersCollection"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.BattleControllers._initController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.BattleControllers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ControllersCollection__ce_onChannelDestroyed", 
    "_ControllersCollection__ce_onChannelInited", 
    "_addController", 
    "_addListeners", 
    "_initController", 
    "_removeController", 
    "_removeListener", 
    "channelsStorage", 
    "clear", 
    "factory", 
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "init", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._initController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection._removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.getControllerByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.getControllersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.hasController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.ControllersCollection.removeControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection.getControllerByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection.getControllersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection.hasController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.IControllersCollection.removeControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.LAZY_CHANNEL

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.channels.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.channels.LobbyControllers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "factory"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.ControllersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.LobbyControllers.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.LobbyControllers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.channels.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.channels.PROTO_TYPE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.XMPP_MUC_CHANNEL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- messenger.gui.Scaleform.channels.BattleControllers - **INHERITS** -> messenger.gui.Scaleform.channels.ControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.BattleControllers - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.BattleControllers._initController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.LobbyControllers - **INHERITS** -> messenger.gui.Scaleform.channels.ControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.LobbyControllers - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.LobbyControllers.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels - **IMPORTS** -> messenger.gui.Scaleform.channels.xmpp (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **INHERITS** -> messenger.gui.interfaces.IControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._removeListener (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._addController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.getController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelInited (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._initController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._removeController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.channels - **IMPORTS** -> messenger.gui.Scaleform.channels.bw (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.IControllersCollection - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.IControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.IControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.IControllersCollection.getController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.IControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.IControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels - **IMPORTS** -> messenger.gui.Scaleform.channels.layout (Runtime module namespace reference)
- messenger.gui.Scaleform.channels - **IMPORTS** -> chat_shared (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2 (Runtime module namespace reference)