# gui.prb_control.entities.base.unit.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.listener
- **Objects:** 48
- **Updated:** 2026-12-02 11:15:17

## Objects

### gui.prb_control.entities.base.unit.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IPrbListener", 
    "IStrongholdListener", 
    "IUnitIntroListener", 
    "IUnitListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "onCommanderIsReady", 
    "onEventFrozenVehiclesChanged", 
    "onPlayersMatching", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onCommanderIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onEventFrozenVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, User Interface, Vehicles

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayersMatchingInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onSlotVehileFiltersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDoBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdOnReadyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, isUnitFreezed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, acceptDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitBrowserErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base.unit.listener.IUnitIntroListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.unit.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.unit.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)