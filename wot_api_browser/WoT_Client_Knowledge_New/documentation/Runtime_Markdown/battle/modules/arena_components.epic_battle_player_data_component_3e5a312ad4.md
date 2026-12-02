# arena_components.epic_battle_player_data_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_components.epic_battle_player_data_component
- **Objects:** 64
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_components.epic_battle_player_data_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/arena_components/epic_battle_player_data_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_SYNC_OBJECTS", 
    "BigWorld", 
    "EpicBattlePlayerDataComponent", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "PlayerDataComponent", 
    "SECTOR_STATE", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "g_playerEvents", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.ARENA_SYNC_OBJECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_EpicBattlePlayerDataComponent__getHQSectorID", 
    "_EpicBattlePlayerDataComponent__getPlayerLives", 
    "_EpicBattlePlayerDataComponent__getPlayerSectorID", 
    "_EpicBattlePlayerDataComponent__getRespawnLane", 
    "_EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated", 
    "_EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated", 
    "_EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted", 
    "_EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated", 
    "_EpicBattlePlayerDataComponent__updatePlayerOutOfLives", 
    "_EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getFrontlineCenters", 
    "getGameTimeToAddPerCapture", 
    "getGameTimeToAddWhenAllCaptured", 
    "getPhysicalLaneForVehicle", 
    "getPhysicalSectorForAllVehicles", 
    "getPhysicalSectorForVehicle", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getPlayerInHQSector", 
    "getPlayerLivesForTeam", 
    "getPlayerLivesForTeamAndGroup", 
    "getPlayersForTeamAndGroup", 
    "getRespawnOffsetsForTeam", 
    "hqSectorID", 
    "physicalLane", 
    "physicalSectorGroup", 
    "playerLives", 
    "playerSectorID", 
    "playerXP", 
    "reinforcementTimer", 
    "respawnLane", 
    "setPhysicalLane", 
    "setPlayerLaneByPlayerGroups", 
    "setPlayerXP", 
    "setPurchasedAbilities"
  ], 
  "bases": [
    "arena_components.player_data_component.PlayerDataComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerList, hasRespawns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getFrontlineCenters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idInPlayerGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerInHQSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.hqSectorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalLane

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalSectorGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerLives

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerSectorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.reinforcementTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.respawnLane

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPhysicalLane

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPurchasedAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchasedAbilities)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### arena_components.epic_battle_player_data_component.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.epic_battle_player_data_component.PlayerDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PlayerDataComponent__getPlayerGroups", 
    "_PlayerDataComponent__getPlayerRank", 
    "_PlayerDataComponent__onTeamRanksUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getTresholdForRanks", 
    "playerGroups", 
    "playerGroupsEnabled", 
    "playerIngameRanksEnabled", 
    "playerRank"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.PlayerDataComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getTresholdForRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroupsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerIngameRanksEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.SECTOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.epic_battle_player_data_component.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.epic_battle_player_data_component.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.epic_battle_player_data_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- arena_components.epic_battle_player_data_component.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_components.epic_battle_player_data_component.defaultdict - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.defaultdict.copy (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **INHERITS** -> arena_components.player_data_component.PlayerDataComponent (Runtime class __bases__)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.activate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPhysicalLane (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerXP (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPurchasedAbilities (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerSectorID (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.hqSectorID (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerLives (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerInHQSector (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getFrontlineCenters (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalSectorGroup (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeam (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.reinforcementTimer (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.respawnLane (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalLane (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerXP (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroups (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.getTresholdForRanks (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.playerRank (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroupsEnabled (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.activate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent.playerIngameRanksEnabled (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank (Runtime class dictionary)
- arena_components.epic_battle_player_data_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- arena_components.epic_battle_player_data_component - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_components.epic_battle_player_data_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_components.epic_battle_player_data_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)