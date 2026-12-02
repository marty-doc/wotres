# gui.battle_control.arena_info.arena_dp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.arena_dp
- **Objects:** 199
- **Updated:** 2026-12-02 11:03:53

## Objects

### gui.battle_control.arena_info.arena_dp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/arena_dp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ArenaDataProvider", 
    "EPIC_BATTLE_KEYS", 
    "IArenaDataProvider", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "MULTIPLE_TEAMS_TYPE", 
    "PLAYER_GUI_PROPS", 
    "PLAYER_RANK", 
    "TEAMS_IN_ARENA", 
    "_INVITATION_STATUS", 
    "_OP", 
    "_logger", 
    "absolute_import", 
    "arena_descrs", 
    "arena_vos", 
    "avatar_getter", 
    "dependency", 
    "first", 
    "iteritems", 
    "logging", 
    "operator", 
    "settings", 
    "squad_finder", 
    "viewvalues", 
    "vos_collections"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "_ArenaDataProvider__accountVIDs", 
    "_ArenaDataProvider__addVehicleInfoVO", 
    "_ArenaDataProvider__avatarsVIDs", 
    "_ArenaDataProvider__checkRequiredData", 
    "_ArenaDataProvider__description", 
    "_ArenaDataProvider__findSquads", 
    "_ArenaDataProvider__getStateFlag", 
    "_ArenaDataProvider__invitationStatuses", 
    "_ArenaDataProvider__playerTeam", 
    "_ArenaDataProvider__playerVehicleID", 
    "_ArenaDataProvider__setPersonalDataOnce", 
    "_ArenaDataProvider__squadFinder", 
    "_ArenaDataProvider__teamsOnArena", 
    "_ArenaDataProvider__tryToGetRequiredData", 
    "_ArenaDataProvider__vInfoVOs", 
    "_ArenaDataProvider__vStatsVOs", 
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getAttachedVehicleID", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfSquads", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isGeneral", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "isVehiclePresented", 
    "lobbyContext", 
    "switchCurrentTeam", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleDogTag", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleSpottedStatus", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IArenaDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, flagName, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, chatCommandState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isStatic, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, spottedStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, chatCommandState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isStatic, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Social Features and Communication

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_dp.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FFA", 
    "MIXED", 
    "TDM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_dp.PLAYER_RANK"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.TEAMS_IN_ARENA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp._INVITATION_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp._OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_info.arena_dp.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_dp.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.arena_info.arena_dp.PLAYER_RANK - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp._INVITATION_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp._OP - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.arena_info.arena_descrs (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.arena_info.arena_vos (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **INHERITS** -> skeletons.gui.battle_session.IArenaDataProvider (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)