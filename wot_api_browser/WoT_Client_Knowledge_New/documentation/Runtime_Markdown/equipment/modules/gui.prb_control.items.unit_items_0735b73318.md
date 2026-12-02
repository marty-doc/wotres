# gui.prb_control.items.unit_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.items.unit_items
- **Objects:** 196
- **Updated:** 2026-12-02 11:15:46

## Objects

### gui.prb_control.items.unit_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/unit_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BadgesHelper", 
    "CREATOR_SLOT_INDEX", 
    "DynamicRosterSettings", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_TYPE", 
    "PlayerUnitInfo", 
    "PredefinedRosterSettings", 
    "REQ_CRITERIA", 
    "ROSTER_TYPE", 
    "ROSTER_TYPE_TO_CLASS", 
    "ReprInjector", 
    "SlotInfo", 
    "SlotState", 
    "SoftException", 
    "SortKey", 
    "SupportedRosterSettings", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UnitCandidatesSortKey", 
    "UnitFlags", 
    "UnitFullData", 
    "UnitRosterSettings", 
    "UnitStats", 
    "VehicleInfo", 
    "_SUPPORTED_ROSTER_SETTINGS", 
    "cmp", 
    "copy", 
    "dependency", 
    "getAccountDatabaseID", 
    "itertools", 
    "namedtuple", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.BadgesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getSelectedBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.BadgesHelper.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.CREATOR_SLOT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.DynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.DynamicRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.IItemsCache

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

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.items.unit_items.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.items.unit_items.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.items.unit_items.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.items.unit_items.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getAvailableSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_items.PlayerUnitInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getRegion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getSlotsToVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.PlayerUnitInfo.getTimeJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.PlayerUnitInfo.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.unit_items.PlayerUnitInfo.isLegionary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PlayerUnitInfo.isOffline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.PredefinedRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.prb_control.items.unit_items.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_items.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE_ROSTER", 
    "COMP7_LIGHT_ROSTER", 
    "COMP7_ROSTER", 
    "EPIC_ROSTER", 
    "EVENT_ROSTER", 
    "FALLOUT_CLASSIC_ROSTER", 
    "FALLOUT_MULTITEAM_ROSTER", 
    "FUN_RANDOM_ROSTER", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX_ROSTER", 
    "SPEC_ROSTER", 
    "SQUAD_ROSTER", 
    "STRONGHOLD_ROSTER", 
    "TOURNAMENT_ROSTER", 
    "UNIT_ROSTER", 
    "_MASK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_items.ReprInjector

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

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.SlotInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "index", 
    "player", 
    "profileVehicle", 
    "state", 
    "vehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.SlotState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isClosed", 
    "isFree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.items.unit_items.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.SortKey"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.SupportedRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "last", 
    "list"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.SupportedRosterSettings.last

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.SupportedRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.SupportedRosterSettings.list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.SupportedRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UNIT_FLAGS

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

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UNIT_ROLE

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

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitCandidatesSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "candidate"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitCandidatesSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitCandidatesSortKey"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags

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

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isArenaFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.UnitFlags.isArenaFinishedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.UnitFlags.isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isDevMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.items.unit_items.UnitFlags.isExternalLegionariesMatchingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isExternalLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isExternalLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isFinishAssemblingStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.UnitFlags.isInArenaChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_items.UnitFlags.isInExternalLegionariesMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_items.UnitFlags.isInQueueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_items.UnitFlags.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isOnlyRosterWaitChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_items.UnitFlags.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isOpenedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFlags.isSearchStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnitStats(unit, flags, stats, playerInfo, slotsIterator)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flags", 
    "playerInfo", 
    "slotsIterator", 
    "stats", 
    "unit"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnitStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnitStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData.playerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData.slotsIterator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData.stats

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitFullData.unit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "TOTAL_SLOTS", 
    "_maxClosedSlots", 
    "_maxEmptySlots", 
    "_maxLegionariesCount", 
    "_maxLevel", 
    "_maxSlots", 
    "_maxTotalLevel", 
    "_minLevel", 
    "_minTotalLevel", 
    "getAllSlotsRange", 
    "getDisabledSlotsRange", 
    "getLegionariesMaxCount", 
    "getLevelsRange", 
    "getMaxClosedSlots", 
    "getMaxEmptySlots", 
    "getMaxLevel", 
    "getMaxSlots", 
    "getMaxTotalLevel", 
    "getMinLevel", 
    "getMinSlots", 
    "getMinTotalLevel", 
    "getPlayersSlotsRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getAllSlotsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getDisabledSlotsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getLegionariesMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getLevelsRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxEmptySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxTotalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinTotalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitRosterSettings.getPlayersSlotsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.unit_items.UnitStats

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnitStats(readyCount, occupiedSlotsCount, openedSlotsCount, freeSlotsCount, curTotalLevel, levelsSeq)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "curTotalLevel", 
    "freeSlotsCount", 
    "levelsSeq", 
    "occupiedSlotsCount", 
    "openedSlotsCount", 
    "readyCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnitStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnitStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.curTotalLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.freeSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.levelsSeq

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.occupiedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.openedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.UnitStats.readyCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.VehicleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getVehicle", 
    "isEmpty", 
    "isReadyToBattle", 
    "itemsCache", 
    "vehClassIdx", 
    "vehInvID", 
    "vehLevel", 
    "vehTypeCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.unit_items.VehicleInfo.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.unit_items.VehicleInfo.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.unit_items.VehicleInfo.isReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.prb_control.items.unit_items.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.items.unit_items.VehicleInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.VehicleInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.VehicleInfo.isEmpty (Runtime class dictionary)
- gui.prb_control.items.unit_items.VehicleInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.VehicleInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.unit_items.VehicleInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.VehicleInfo.isReadyToBattle (Runtime class dictionary)
- gui.prb_control.items.unit_items.SlotState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.items.unit_items.DynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.SupportedRosterSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SupportedRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.SupportedRosterSettings.list (Runtime class dictionary)
- gui.prb_control.items.unit_items.SupportedRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.SupportedRosterSettings.last (Runtime class dictionary)
- gui.prb_control.items.unit_items.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.items.unit_items.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.items.unit_items.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SortKey - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.SortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.items.unit_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.prb_control.items.unit_items.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.items.unit_items.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.items.unit_items.SlotInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitFullData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitFullData.slotsIterator (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFullData._make (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitFullData.playerInfo (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFullData._replace (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFullData._asdict (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitFullData.unit (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitFullData.stats (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitFullData.flags (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.items.unit_items.PredefinedRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.items.unit_items - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.items.unit_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.items.unit_items - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.prb_control.items.unit_items.UnitStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitStats._make (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.openedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.curTotalLevel (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.freeSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitStats._replace (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitStats._asdict (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.readyCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.levelsSeq (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.unit_items.UnitStats.occupiedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitRosterSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMaxEmptySlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMinSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMaxSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getAllSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMinLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getLegionariesMaxCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMaxLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getLevelsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMinTotalLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getPlayersSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMaxClosedSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getMaxTotalLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitRosterSettings.getDisabledSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitCandidatesSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitCandidatesSortKey - **DECLARES_METHOD** -> gui.prb_control.items.unit_items.UnitCandidatesSortKey._cmp (Runtime class dictionary)