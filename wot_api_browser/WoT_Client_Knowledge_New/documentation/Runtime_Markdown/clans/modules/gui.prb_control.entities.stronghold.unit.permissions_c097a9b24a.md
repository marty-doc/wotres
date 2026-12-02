# gui.prb_control.entities.stronghold.unit.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.entities.stronghold.unit.permissions
- **Objects:** 69
- **Updated:** 2026-12-02 11:15:35

## Objects

### gui.prb_control.entities.stronghold.unit.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/stronghold/unit/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLAN_MEMBER_FLAGS", 
    "IUnitPermissions", 
    "ReprInjector", 
    "StrongholdBrowserPermissions", 
    "StrongholdPermissions", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UNIT_ROLE_BY_RESERVE_TYPE", 
    "UnitPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.CLAN_MEMBER_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeConsumables", 
    "canChangeExtraEquipmentRole", 
    "canChangeLeadership", 
    "canChangeUnitState", 
    "canCreateSquad", 
    "canKick", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetVehicle", 
    "canStealLeadership", 
    "isClanLead", 
    "isClanStaffOfficer", 
    "isClanSubLead", 
    "isEquipmentCommander", 
    "isInIdle", 
    "isNotFreezed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeExtraEquipmentRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanStaffOfficer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanSubLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isNotFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UNIT_FLAGS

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UNIT_ROLE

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanSubLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanStaffOfficer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isNotFreezed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeExtraEquipmentRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isInIdle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isEquipmentCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.CLAN_MEMBER_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.isCommander (Runtime class dictionary)