# gui.login.Servers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.login.Servers
- **Objects:** 20
- **Updated:** 2026-12-02 11:14:28

## Objects

### gui.login.Servers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/Servers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DevelopmentServers", 
    "Event", 
    "GUI_SETTINGS", 
    "REQUEST_RATE", 
    "Servers", 
    "Settings", 
    "g_preDefinedHosts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.DevelopmentServers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "updateServerList"
  ], 
  "bases": [
    "gui.login.Servers.Servers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.DevelopmentServers.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.DevelopmentServers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.DevelopmentServers.updateServerList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.DevelopmentServers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.login.Servers.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.login.Servers.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.login.Servers.REQUEST_RATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.login.Servers.Servers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Servers__onServerUpdate", 
    "_setServerList", 
    "fini", 
    "onServersStatusChanged", 
    "selectedServer", 
    "selectedServerIdx", 
    "serverList", 
    "setServerPreselection", 
    "startListenCsisQuery", 
    "updateServerList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers._Servers__onServerUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers._setServerList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseServerList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.onServersStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.selectedServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.selectedServerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.serverList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.setServerPreselection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.startListenCsisQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startListen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.Servers.updateServerList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Servers.Servers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.login.Servers.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.login.Servers - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.login.Servers - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.login.Servers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.Servers.Servers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers.onServersStatusChanged (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_PROPERTY** -> gui.login.Servers.Servers.selectedServer (Runtime property descriptor)
- gui.login.Servers.Servers - **DECLARES_PROPERTY** -> gui.login.Servers.Servers.selectedServerIdx (Runtime property descriptor)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers.fini (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers.setServerPreselection (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers.updateServerList (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers._Servers__onServerUpdate (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_PROPERTY** -> gui.login.Servers.Servers.serverList (Runtime property descriptor)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers.startListenCsisQuery (Runtime class dictionary)
- gui.login.Servers.Servers - **DECLARES_METHOD** -> gui.login.Servers.Servers._setServerList (Runtime class dictionary)
- gui.login.Servers.REQUEST_RATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.Servers.DevelopmentServers - **INHERITS** -> gui.login.Servers.Servers (Runtime class __bases__)
- gui.login.Servers.DevelopmentServers - **DECLARES_METHOD** -> gui.login.Servers.DevelopmentServers.fini (Runtime class dictionary)
- gui.login.Servers.DevelopmentServers - **DECLARES_METHOD** -> gui.login.Servers.DevelopmentServers.updateServerList (Runtime class dictionary)
- gui.login.Servers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.login.Servers.Event - **DECLARES_METHOD** -> gui.login.Servers.Event.clear (Runtime class dictionary)
- gui.login.Servers - **IMPORTS** -> BigWorld (Runtime module namespace reference)