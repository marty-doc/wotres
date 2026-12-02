# gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider
- **Objects:** 29
- **Updated:** 2026-12-02 11:01:43

## Objects

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PrimeTimesServersDataProvider", 
    "R", 
    "ServersDataProvider", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrimeTimesServersDataProvider__getMaxPrimeTimes", 
    "_makeVO", 
    "getDefaultSelectedServer", 
    "updatePrimeTimes"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.getDefaultSelectedServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serversList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.updatePrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, primeTimesForDay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (incomeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pingStatus, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.isColorBlind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.resetSelectedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.getDefaultSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.updatePrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.rebuildList (Runtime class dictionary)