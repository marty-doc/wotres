# messenger.proto

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto
- **Objects:** 126
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BWProtoPlugin", 
    "BWProtoPlugin_chat2", 
    "BWServerSettings", 
    "BWServerSettings_chat2", 
    "IProtoPlugin", 
    "MigrationPlugin", 
    "MigrationServerSettings", 
    "PROTO_TYPE", 
    "PROTO_TYPE_NAMES", 
    "ProtoPluginsDecorator", 
    "ROPropertyMeta", 
    "ServerSettings", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppPlugin", 
    "XmppServerSettings", 
    "_SUPPORTED_PROTO_PLUGINS", 
    "_SUPPORTED_PROTO_SETTINGS", 
    "_proto_type_getter", 
    "absolute_import", 
    "bw", 
    "bw_chat2", 
    "entities", 
    "events", 
    "interfaces", 
    "migration", 
    "notations", 
    "proto_getter", 
    "search_processor", 
    "settings_getter", 
    "shared_errors", 
    "shared_find_criteria", 
    "shared_messages", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "with_metaclass", 
    "xmpp"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_BWProtoPlugin__defaultErrorHandler", 
    "_BWProtoPlugin__errorsHandlers", 
    "_BWProtoPlugin__getClanListener", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__onActionFailure", 
    "_BWProtoPlugin__onChatBanned", 
    "_BWProtoPlugin__onCommandInCooldown", 
    "_BWProtoPlugin__onMemberBanned", 
    "_BWProtoPlugin__passError", 
    "_addChatActionsListeners", 
    "_removeChatActionsListeners", 
    "channels", 
    "clanListener", 
    "clear", 
    "connect", 
    "disconnect", 
    "isConnected", 
    "onChatActionFailure", 
    "serviceChannel", 
    "setFilters", 
    "users", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__getClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onActionFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onChatBanned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onMemberBanned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._BWProtoPlugin__passError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin._addChatActionsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.BWProtoPlugin._removeChatActionsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.BWProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.onChatActionFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BWProtoPlugin__adminChat", 
    "_BWProtoPlugin__arenaChat", 
    "_BWProtoPlugin__battleCmd", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__provider", 
    "_BWProtoPlugin__unitChat", 
    "_BWProtoPlugin__users", 
    "_BWProtoPlugin__voipCtrl", 
    "_BWProtoPlugin__voipProvider", 
    "adminChat", 
    "arenaChat", 
    "battleCmd", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "onActionReceived", 
    "provider", 
    "setFilters", 
    "unitChat", 
    "users", 
    "view", 
    "voipController", 
    "voipProvider"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.adminChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.arenaChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.BWProtoPlugin_chat2.battleCmd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.BWProtoPlugin_chat2.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.BWProtoPlugin_chat2.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.onActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.provider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.unitChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.users

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWProtoPlugin_chat2.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication, User Interface

### messenger.proto.BWProtoPlugin_chat2.voipController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.BWProtoPlugin_chat2.voipProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.BWServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.BWServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.BWServerSettings_chat2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.BWServerSettings_chat2.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.BWServerSettings_chat2"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.IProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Replays and Battle Recording, Social Features and Communication

### messenger.proto.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.IProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.MigrationPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_MigrationPlugin__bw2Proto", 
    "_MigrationPlugin__bwProto", 
    "_MigrationPlugin__contacts", 
    "_MigrationPlugin__messages", 
    "_MigrationPlugin__onPluginConnected", 
    "_MigrationPlugin__onPluginDisconnected", 
    "_MigrationPlugin__xmppProto", 
    "clear", 
    "connect", 
    "contacts", 
    "disconnect", 
    "isConnected", 
    "messages"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin._MigrationPlugin__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.MigrationServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.MigrationServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.MigrationServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.PROTO_TYPE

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

**Additional Topics:** Social Features and Communication

### messenger.proto.ProtoPluginsDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_invoke", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.BW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.BW_CHAT2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.ProtoPluginsDecorator.MIGRATION

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.XMPP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Replays and Battle Recording, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.ProtoPluginsDecorator.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.proto.ROPropertyMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.ServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_getSystemChannels", 
    "_isXmppEnabled", 
    "_isXmppMucChannelEnabled", 
    "_isXmppUserRoomsEnabled", 
    "clear", 
    "getSystemChannels", 
    "isUserRoomsEnabled", 
    "isXmppClansEnabled", 
    "update", 
    "useToShowContacts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.BW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.BW_CHAT2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.ServerSettings.MIGRATION

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.XMPP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings._getSystemChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, Social Features and Communication

### messenger.proto.ServerSettings._isXmppEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings._isXmppMucChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings._isXmppUserRoomsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.getSystemChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, Social Features and Communication

### messenger.proto.ServerSettings.isUserRoomsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.isXmppClansEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, Social Features and Communication

### messenger.proto.ServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.ServerSettings.useToShowContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.ServerSettings"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.XMPP_MUC_CHANNEL_TYPE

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

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_XmppPlugin__clanListener", 
    "_XmppPlugin__clearClanListener", 
    "_XmppPlugin__client", 
    "_XmppPlugin__connection", 
    "_XmppPlugin__contacts", 
    "_XmppPlugin__finiClientEnv", 
    "_XmppPlugin__getClanListener", 
    "_XmppPlugin__initClientEnv", 
    "_XmppPlugin__isClientInited", 
    "_XmppPlugin__logger", 
    "_XmppPlugin__messages", 
    "_XmppPlugin__nicknameResolver", 
    "clanListener", 
    "clear", 
    "client", 
    "connect", 
    "contacts", 
    "disconnect", 
    "init", 
    "isConnected", 
    "logger", 
    "messages", 
    "nicknames", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin._XmppPlugin__clearClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.XmppPlugin._XmppPlugin__finiClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.XmppPlugin._XmppPlugin__getClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.XmppPlugin._XmppPlugin__initClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.XmppPlugin.clanListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.XmppPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.XmppPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.logger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.XmppPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.nicknames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.XmppPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.XmppServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "altConnections", 
    "boshConnections", 
    "clear", 
    "connections", 
    "domain", 
    "enabled", 
    "getChannelByType", 
    "getConnectionsIterator", 
    "getFullJID", 
    "isEnabled", 
    "isMucServiceAllowed", 
    "mucServices", 
    "port", 
    "resource", 
    "update", 
    "userRoomsService"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.getChannelByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.getConnectionsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.XmppServerSettings.getFullJID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.isMucServiceAllowed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.XmppServerSettings.userRoomsService

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto._proto_type_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto._proto_type_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto._proto_type_getter"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.proto_getter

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

**Additional Topics:** Social Features and Communication

### messenger.proto.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.proto_getter"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.settings_getter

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

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.settings_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.settings_getter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

## Relationships

- messenger.proto - **IMPORTS** -> messenger.proto.search_processor (Runtime module namespace reference)
- messenger.proto.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto - **IMPORTS** -> messenger.proto.xmpp (Runtime module namespace reference)
- messenger.proto.BWServerSettings_chat2 - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.BWServerSettings_chat2 - **DECLARES_METHOD** -> messenger.proto.BWServerSettings_chat2.isEnabled (Runtime class dictionary)
- messenger.proto - **IMPORTS** -> messenger.proto.notations (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.bw (Runtime module namespace reference)
- messenger.proto.XmppPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.settings_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.settings_getter - **DECLARES_METHOD** -> messenger.proto.settings_getter.get (Runtime class dictionary)
- messenger.proto - **IMPORTS** -> messenger.proto.interfaces (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.shared_messages (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.shared_find_criteria (Runtime module namespace reference)
- messenger.proto.BWProtoPlugin_chat2 - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.users (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.onActionReceived (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.isConnected (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.connect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.arenaChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.voipController (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.voipProvider (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.unitChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.adminChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.battleCmd (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.disconnect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.clear (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.init (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_PROPERTY** -> messenger.proto.BWProtoPlugin_chat2.provider (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.setFilters (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.goToReplay (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin_chat2.view (Runtime class dictionary)
- messenger.proto.BWServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.BWServerSettings - **DECLARES_METHOD** -> messenger.proto.BWServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.BWProtoPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__onMemberBanned (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__onChatBanned (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._removeChatActionsListeners (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.onChatActionFailure (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__passError (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._addChatActionsListeners (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__onActionFailure (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.isXmppClansEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_PROPERTY** -> messenger.proto.ServerSettings.XMPP (Runtime property descriptor)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.useToShowContacts (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.update (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_PROPERTY** -> messenger.proto.ServerSettings.BW (Runtime property descriptor)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.getSystemChannels (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings._isXmppUserRoomsEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings._isXmppEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.isUserRoomsEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings._getSystemChannels (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings.clear (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_PROPERTY** -> messenger.proto.ServerSettings.MIGRATION (Runtime property descriptor)
- messenger.proto.ServerSettings - **DECLARES_METHOD** -> messenger.proto.ServerSettings._isXmppMucChannelEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings - **DECLARES_PROPERTY** -> messenger.proto.ServerSettings.BW_CHAT2 (Runtime property descriptor)
- messenger.proto.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.XmppServerSettings - **DECLARES_PROPERTY** -> messenger.proto.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.ROPropertyMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- messenger.proto.ProtoPluginsDecorator - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.disconnect (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.connect (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.proto.ProtoPluginsDecorator.XMPP (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.clear (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator._invoke (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.init (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.proto.ProtoPluginsDecorator.BW (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.proto.ProtoPluginsDecorator.MIGRATION (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.proto.ProtoPluginsDecorator.BW_CHAT2 (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.setFilters (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.goToReplay (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.proto.ProtoPluginsDecorator.view (Runtime class dictionary)
- messenger.proto - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.entities (Runtime module namespace reference)
- messenger.proto.MigrationServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.MigrationServerSettings - **DECLARES_METHOD** -> messenger.proto.MigrationServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto - **IMPORTS** -> messenger.proto.bw_chat2 (Runtime module namespace reference)
- messenger.proto._proto_type_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto._proto_type_getter - **DECLARES_METHOD** -> messenger.proto._proto_type_getter.get (Runtime class dictionary)
- messenger.proto.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.proto_getter - **DECLARES_METHOD** -> messenger.proto.proto_getter.get (Runtime class dictionary)
- messenger.proto - **IMPORTS** -> messenger.proto.events (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.shared_errors (Runtime module namespace reference)
- messenger.proto - **IMPORTS** -> messenger.proto.migration (Runtime module namespace reference)