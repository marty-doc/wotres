# messenger.proto.xmpp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp
- **Objects:** 28
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.xmpp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "XmppCooldownManager", 
    "XmppPlugin", 
    "XmppServerSettings", 
    "absolute_import", 
    "connection", 
    "contacts", 
    "decorators", 
    "entities", 
    "errors", 
    "extensions", 
    "find_criteria", 
    "gloox_constants", 
    "gloox_wrapper", 
    "jid", 
    "log_output", 
    "logger", 
    "messages", 
    "plugin", 
    "resources", 
    "spa_requesters", 
    "wrappers", 
    "xmpp_clan_listener", 
    "xmpp_constants", 
    "xmpp_items", 
    "xmpp_limits", 
    "xmpp_string_grep", 
    "xmpp_string_utils"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin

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

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__clearClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__finiClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__getClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__initClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.clanListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.logger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.nicknames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.XmppPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings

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

### messenger.proto.xmpp.XmppServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.getChannelByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.getConnectionsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.getFullJID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.isMucServiceAllowed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.userRoomsService

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.wrappers (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_clan_listener (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.messages (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_limits (Runtime module namespace reference)
- messenger.proto.xmpp.XmppPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.gloox_constants (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.XmppCooldownManager (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_constants (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.contacts (Runtime module namespace reference)
- messenger.proto.xmpp.XmppServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.xmpp.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.plugin (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_string_grep (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.gloox_wrapper (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.connection (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.log_output (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.resources (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.spa_requesters (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.extensions (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.logger (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.decorators (Runtime module namespace reference)
- messenger.proto.xmpp - **IMPORTS** -> messenger.proto.xmpp.xmpp_items (Runtime module namespace reference)