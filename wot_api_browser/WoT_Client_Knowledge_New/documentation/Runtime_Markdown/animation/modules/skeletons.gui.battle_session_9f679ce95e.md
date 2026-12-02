# skeletons.gui.battle_session

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.battle_session
- **Objects:** 249
- **Updated:** 2026-12-02 11:22:46

## Objects

### skeletons.gui.battle_session

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/battle_session.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IArenaDataProvider", 
    "IBattleClientCache", 
    "IBattleContext", 
    "IBattleSessionProvider", 
    "IClientArenaVisitor", 
    "IDynamicControllersLocator", 
    "ISharedControllersLocator", 
    "ISquadInvitationsHandler", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.buildStatsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.buildVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.clearInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.clearStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.defaultInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getActiveVehiclesGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getAlliesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getAllyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getAllyVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getEnemiesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getEnemyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getNumberOfTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getPersonalDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getTeamIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getTeamsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getVehIDByAccDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesCountInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesItemsGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesStatsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isAllyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isMultipleTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gui.battle_session.IArenaDataProvider.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gui.battle_session.IArenaDataProvider.isRequiredDataExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.updateChatCommandState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, chatCommandState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.battle_session.IArenaDataProvider.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isStatic, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleClientCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleClientCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleClientCache.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleClientCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleClientCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.createPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.extractLastArenaWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaRespawnIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getArenaWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.battle_session.IBattleContext.getGuiEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.battle_session.IBattleContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getPlayerFullNameParts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getPlayerName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getSelectedQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getSelectedQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getTeamName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleContext.hasSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isAlly

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isEnemy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isInTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gui.battle_session.IBattleContext.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gui.battle_session.IBattleContext.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.resetPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.setLastArenaWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.setPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleContext.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.battle_session.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.battle_session.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### skeletons.gui.battle_session.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### skeletons.gui.battle_session.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### skeletons.gui.battle_session.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "bonus", 
    "clear", 
    "extra", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.extra

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Client-Server Communication, Equipment and Consumables

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getComponentSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, User Interface, Client-Server Communication, Entities and Components

### skeletons.gui.battle_session.IClientArenaVisitor.getRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPointsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getVehicleCircularAoiRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMaxRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMinRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### skeletons.gui.battle_session.IClientArenaVisitor.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasBattleNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasCommendationsMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasDynSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasGameEndMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasHealthBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### skeletons.gui.battle_session.IClientArenaVisitor.hasLiveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasPointsOfInterest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasRage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasRespawns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.hasW2gtTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaFogOfWarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaInWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaLeaveAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isBattleEndWarningEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isEnableExternalRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.isSoloTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IClientArenaVisitor.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.appearanceCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.IDynamicControllersLocator.battleField

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.battleHints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.battleNotifier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.commendationsMessagesController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.deathScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.IDynamicControllersLocator.debug

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.dogTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.dynSquads

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.gameNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.getControllerByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.maps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.overrideSettingsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.pointsOfInterest

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.prebattleHighlightsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.prebattleSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.progressTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.radar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.repair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.respawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.shotsResultSound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.IDynamicControllersLocator.soundPlayers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.IDynamicControllersLocator.spawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.teamBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.vehicleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.vseHUDSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.IDynamicControllersLocator.w2GTBattleController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.aimingSounds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Entities and Components

### skeletons.gui.battle_session.ISharedControllersLocator.ammo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.anonymizerFakesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.areaMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.arenaBorder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.arenaLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.arenaPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.armorFlashlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Logic, Entities and Components

### skeletons.gui.battle_session.ISharedControllersLocator.autoShootCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.battleSpamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.calloutCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.ISharedControllersLocator.chatCommands

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.crosshair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.ISharedControllersLocator.deathzones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.drrScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.equipments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.feedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.hitDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.ISharedControllersLocator.ingameHelp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.killCamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.mapZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.optionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gui.battle_session.ISharedControllersLocator.personalEfficiencyCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.prebattleSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.privateStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.questProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.spectator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.spottingIndicatorsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.ISharedControllersLocator.vehiclePassenger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.vehiclesTracking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.battle_session.ISharedControllersLocator.viewPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.battle_session.ISquadInvitationsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "accept", 
    "clear", 
    "reject", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.battle_session.ISquadInvitationsHandler.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.battle_session.ISquadInvitationsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.battle_session.ISquadInvitationsHandler.reject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.battle_session.ISquadInvitationsHandler.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- skeletons.gui.battle_session.IClientArenaVisitor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.extra (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasDogTag (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.gui (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getRoundLength (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.type (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.bonus (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasRespawns (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.modifiers (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IClientArenaVisitor.vehicles (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.hasRage (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor - **DECLARES_METHOD** -> skeletons.gui.battle_session.IClientArenaVisitor.clear (Runtime class dictionary)
- skeletons.gui.battle_session - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.battle_session.ISharedControllersLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.prebattleSetups (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.arenaPeriod (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.armorFlashlight (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.feedback (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.vehicleState (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.mapZones (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.calloutCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.arenaBorder (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.aimingSounds (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.questProgress (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.privateStats (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.arenaLoad (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.deathzones (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.viewPoints (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.drrScale (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.hitDirection (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.equipments (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.chatCommands (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.optionalDevices (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.killCamCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.messages (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.areaMarker (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.ingameHelp (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.crosshair (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.spectator (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.ISharedControllersLocator.ammo (Runtime property descriptor)
- skeletons.gui.battle_session.ISquadInvitationsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.ISquadInvitationsHandler - **DECLARES_METHOD** -> skeletons.gui.battle_session.ISquadInvitationsHandler.send (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler - **DECLARES_METHOD** -> skeletons.gui.battle_session.ISquadInvitationsHandler.reject (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler - **DECLARES_METHOD** -> skeletons.gui.battle_session.ISquadInvitationsHandler.clear (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler - **DECLARES_METHOD** -> skeletons.gui.battle_session.ISquadInvitationsHandler.accept (Runtime class dictionary)
- skeletons.gui.battle_session.IDynamicControllersLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.spawn (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.repair (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.soundPlayers (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.dynSquads (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.appearanceCache (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.radar (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.gameNotifications (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_METHOD** -> skeletons.gui.battle_session.IDynamicControllersLocator.getControllerByID (Runtime class dictionary)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.vehicleCount (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.teamBases (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.battleField (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.missions (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.progression (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.deathScreen (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.respawn (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.maps (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.progressTimer (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.dogTags (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.debug (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.battleNotifier (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IDynamicControllersLocator.battleHints (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleClientCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleClientCache - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleClientCache.load (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleClientCache.clear (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleClientCache.save (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleClientCache.getRecord (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.buildStatsData (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getAllyTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.clearStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isAlly (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isAllyTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getSquadSizes (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getReservesModifier (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isTeamKiller (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.defaultInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.clearInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getVehicleStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isSquadMan (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IArenaDataProvider.clear (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.dynamic (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.battleCache (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.start (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.exit (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.stop (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.shared (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> skeletons.gui.battle_session.IBattleSessionProvider.invitations (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.getCtx (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getTeamName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaWinString (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getPlayerFullName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isInTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaDP (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isSquadMan (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getPlayerFullNameParts (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isCurrentPlayer (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isInvitationEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaScreenIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.hasSquadRestrictions (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaTypeName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.start (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isAlly (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getSelectedQuestIDs (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getSessionIDByVehID (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getSelectedQuestInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.setLastArenaWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getPlayerName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getVehIDBySessionID (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.stop (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaRespawnIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaSmallIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isPlayerObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isTeamKiller (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaDescriptionString (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.isEnemy (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getArenaFrameLabel (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getGuiEventType (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext - **DECLARES_METHOD** -> skeletons.gui.battle_session.IBattleContext.getPlayerGuiProps (Runtime class dictionary)