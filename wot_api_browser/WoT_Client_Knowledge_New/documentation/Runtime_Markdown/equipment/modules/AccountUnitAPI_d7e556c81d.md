# AccountUnitAPI

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AccountUnitAPI
- **Objects:** 66
- **Updated:** 2026-12-02 10:56:35

## Objects

### AccountUnitAPI

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/AccountUnitAPI.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountUnitAPI", 
    "CLIENT_UNIT_CMD", 
    "INV_ID_CLEAR_VEHICLE", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "TOptional", 
    "UNIT_API", 
    "UNIT_API_NAMES", 
    "UNIT_SLOT", 
    "UnitClientAPI", 
    "UnitRosterSlot", 
    "absolute_import", 
    "getOriginalRequestID", 
    "getUnitApiID", 
    "json", 
    "makeServerRequestID", 
    "viewitems"
  ]
}

### AccountUnitAPI.AccountUnitAPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "createEx", 
    "doCmd", 
    "join", 
    "joinEx", 
    "sendInvites", 
    "setRosterSlots"
  ], 
  "bases": []
}

### AccountUnitAPI.AccountUnitAPI.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, prebattleType, eventArg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.createEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, prebattleType, param32, param64, paramStr, paramPython)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, cmdID, param32, param64, paramString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.joinEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

**Additional Topics:** Social Features and Communication

### AccountUnitAPI.AccountUnitAPI.setRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, rosterSlotKeys, rosterSlotValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

**Additional Topics:** Matchmaker and Matchmaking

### AccountUnitAPI.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ASSIGN_UNIT_MEMBER", 
    "CHANGE_FUN_EVENT_ID", 
    "CLOSE_UNIT_SLOT", 
    "FIT_UNIT_MEMBER", 
    "GIVE_LEADERSHIP", 
    "KICK_UNIT_PLAYER", 
    "LEAVE_UNIT", 
    "LOCK_UNIT", 
    "NONE", 
    "OPEN_UNIT", 
    "REASSIGN_UNIT_MEMBER", 
    "SET_ARENA_TYPE", 
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "SET_GAMEPLAYS_MASK", 
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "SET_ROSTER_SLOT", 
    "SET_SQUAD_SIZE", 
    "SET_UNIT_COMMENT", 
    "SET_UNIT_DEV_MODE", 
    "SET_UNIT_MEMBER", 
    "SET_UNIT_MEMBER_READY", 
    "SET_UNIT_VEHICLE", 
    "SET_UNIT_VEHICLE_TYPE", 
    "SET_VEHICLE_LIST", 
    "START_AUTO_SEARCH", 
    "START_UNIT_BATTLE", 
    "STOP_AUTO_SEARCH", 
    "STOP_UNIT_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.INV_ID_CLEAR_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### AccountUnitAPI.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### AccountUnitAPI.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### AccountUnitAPI.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### AccountUnitAPI.TOptional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AccountUnitAPI.UNIT_API

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLIENT", 
    "EXTERNAL_API", 
    "NONE", 
    "TMS", 
    "WGSH"
  ], 
  "bases": []
}

### AccountUnitAPI.UNIT_SLOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### AccountUnitAPI.UnitClientAPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_callAPI", 
    "_callUnitAPI", 
    "_doCreate", 
    "_doUnitCmd", 
    "assign", 
    "closeSlot", 
    "create", 
    "createBattleRoyaleSquad", 
    "createEpicSquad", 
    "createEventSquad", 
    "createFunRandomSquad", 
    "createMapboxSquad", 
    "createSquad", 
    "createSquadByPrbType", 
    "createSquadByQueueType", 
    "doUnitCmd", 
    "fit", 
    "getUnitMgrID", 
    "giveLeadership", 
    "invite", 
    "join", 
    "kick", 
    "leave", 
    "lockUnit", 
    "openUnit", 
    "reassign", 
    "setAllRosterSlots", 
    "setArenaType", 
    "setComment", 
    "setDevMode", 
    "setGameplaysMask", 
    "setMember", 
    "setReady", 
    "setRosterSlot", 
    "setVehicle", 
    "setVehicleList", 
    "setVehicleType", 
    "startAutoSearch", 
    "startBattle", 
    "stopAutoSearch", 
    "stopBattle", 
    "unassign", 
    "unfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI._callAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI._callUnitAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI._doCreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI._doUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createEpicSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createEventSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### AccountUnitAPI.UnitClientAPI.createFunRandomSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createMapboxSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createSquadByPrbType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.createSquadByQueueType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking

### AccountUnitAPI.UnitClientAPI.doUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.fit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.getUnitMgrID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### AccountUnitAPI.UnitClientAPI.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.lockUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.openUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.reassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setAllRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking

### AccountUnitAPI.UnitClientAPI.setArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strComment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setDevMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setGameplaysMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplaysMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setMember

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.setRosterSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking

### AccountUnitAPI.UnitClientAPI.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Vehicles

### AccountUnitAPI.UnitClientAPI.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Vehicles

### AccountUnitAPI.UnitClientAPI.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication, Vehicles

### AccountUnitAPI.UnitClientAPI.startAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userFilterFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.startBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### AccountUnitAPI.UnitClientAPI.stopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.stopBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### AccountUnitAPI.UnitClientAPI.unassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitClientAPI.unfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

**Additional Topics:** Client-Server Communication

### AccountUnitAPI.UnitRosterSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### AccountUnitAPI.getOriginalRequestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverRequestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### AccountUnitAPI.getUnitApiID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverRequestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AccountUnitAPI.makeServerRequestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitApiID, webRequestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### AccountUnitAPI.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.joinEx (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.setRosterSlots (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.createEx (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.join (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.sendInvites (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.doCmd (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI - **DECLARES_METHOD** -> AccountUnitAPI.AccountUnitAPI.create (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.stopAutoSearch (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setAllRosterSlots (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createFunRandomSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.unfit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.unassign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setVehicle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.assign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setMember (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.fit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.closeSlot (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setRosterSlot (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setDevMode (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createEpicSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createEventSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createMapboxSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.startBattle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.openUnit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.kick (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.lockUnit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setGameplaysMask (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.invite (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setVehicleType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI._callAPI (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.doUnitCmd (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createSquadByPrbType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createSquadByQueueType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI._doUnitCmd (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.startAutoSearch (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setVehicleList (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.createBattleRoyaleSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.giveLeadership (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI._doCreate (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.join (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setComment (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI._callUnitAPI (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.leave (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setArenaType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.setReady (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.reassign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.getUnitMgrID (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.stopBattle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI - **DECLARES_METHOD** -> AccountUnitAPI.UnitClientAPI.create (Runtime class dictionary)
- AccountUnitAPI - **IMPORTS** -> json (Runtime module namespace reference)
- AccountUnitAPI.UnitRosterSlot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)