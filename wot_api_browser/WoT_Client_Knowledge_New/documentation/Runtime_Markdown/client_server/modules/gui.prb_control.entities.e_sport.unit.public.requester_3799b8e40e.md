# gui.prb_control.entities.e_sport.unit.public.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.prb_control.entities.e_sport.unit.public.requester
- **Objects:** 54
- **Updated:** 2026-12-02 11:15:21

## Objects

### gui.prb_control.entities.e_sport.unit.public.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IItemsCache", 
    "IPrbListRequester", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PrbCooldownManager", 
    "REQUEST_TYPE", 
    "UnitsListIterator", 
    "UnitsListRequester", 
    "UnitsUpdateIterator", 
    "Waiting", 
    "dependency", 
    "prb_getters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requester, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_UnitsListRequester__navLeft", 
    "_UnitsListRequester__navRight", 
    "_UnitsListRequester__recenter", 
    "_UnitsListRequester__refresh", 
    "_UnitsListRequester__unitBrowser_onUnitsListReceived", 
    "_UnitsListRequester__unitBrowser_onUnitsListUpdated", 
    "addCacheItem", 
    "getCacheItem", 
    "itemsCache", 
    "removeCacheItem", 
    "request", 
    "setSelectedID", 
    "start", 
    "stop", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__recenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.addCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.getCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfdUnitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.removeCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfdUnitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitTypeFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsUpdateIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requester, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.e_sport.unit.public.requester - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.removeCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.subscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.getCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.addCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navLeft (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navRight (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__refresh (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__recenter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.setSelectedID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.cancelCallback (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isOpened (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.rollback (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.show (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isResumeLocked (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.snapshort (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.close (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.hide (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.resume (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isSuspended (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isVisible (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.suspend (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaitingView (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.stop (Runtime class dictionary)