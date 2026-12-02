# gui.prb_control.entities.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.listener
- **Objects:** 66
- **Updated:** 2026-12-02 11:15:24

## Objects

### gui.prb_control.entities.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IGlobalListener", 
    "ILegacyListener", 
    "IPrbListener", 
    "IPreQueueListener", 
    "IStrongholdListener", 
    "IUnitListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IPrbListener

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

### gui.prb_control.entities.listener.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IPreQueueListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### gui.prb_control.entities.listener.IStrongholdListener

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

### gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, User Interface, Vehicles

### gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayersMatchingInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, isUnitFreezed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.listener.IUnitListener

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

### gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

## Relationships

- gui.prb_control.entities.listener.IPreQueueListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)