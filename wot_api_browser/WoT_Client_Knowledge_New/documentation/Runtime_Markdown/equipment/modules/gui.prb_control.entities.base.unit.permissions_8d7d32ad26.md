# gui.prb_control.entities.base.unit.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.permissions
- **Objects:** 81
- **Updated:** 2026-12-02 11:15:17

## Objects

### gui.prb_control.entities.base.unit.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IPrbPermissions", 
    "IUnitPermissions", 
    "ReprInjector", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UnitFlags", 
    "UnitIntroPermissions", 
    "UnitPermissions", 
    "account_helpers"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.ReprInjector"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.ReprInjector"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UNIT_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_FINISHED", 
    "CHANGED_STATE_ASQ", 
    "DEFAULT", 
    "DEV_MODE", 
    "EXTERNAL_LEGIONARIES_MATCHING", 
    "FINISH_ASSEMBLING", 
    "INVITE_ONLY", 
    "IN_ARENA", 
    "IN_PRE_ARENA", 
    "IN_QUEUE", 
    "IN_ROSTER_WAIT", 
    "IN_SEARCH", 
    "IS_DYNAMIC", 
    "IS_EXTERNAL_LOCK", 
    "KEEP_OFFLINE_ROSTER", 
    "LOCKED", 
    "MODAL_STATES", 
    "PRE_QUEUE", 
    "PRE_SEARCH", 
    "RATED_BATTLE_FORBIDDEN", 
    "SORTIES_FORBIDDEN"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_UnitFlags__flags", 
    "_UnitFlags__flagsDiff", 
    "_UnitFlags__isReady", 
    "isArenaFinished", 
    "isArenaFinishedChanged", 
    "isChanged", 
    "isDevMode", 
    "isExternalLegionariesMatchingChanged", 
    "isExternalLocked", 
    "isExternalLockedStateChanged", 
    "isFinishAssembling", 
    "isFinishAssemblingStateChanged", 
    "isFreezed", 
    "isInArena", 
    "isInArenaChanged", 
    "isInExternalLegionariesMatching", 
    "isInIdle", 
    "isInQueue", 
    "isInQueueChanged", 
    "isInSearch", 
    "isLocked", 
    "isLockedStateChanged", 
    "isOnlyRosterWaitChanged", 
    "isOpened", 
    "isOpenedStateChanged", 
    "isReady", 
    "isSearchStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinishedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isDevMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLegionariesMatchingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssemblingStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArenaChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInExternalLegionariesMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOnlyRosterWaitChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpenedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isSearchStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.permissions.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions.isCommander (Runtime class dictionary)