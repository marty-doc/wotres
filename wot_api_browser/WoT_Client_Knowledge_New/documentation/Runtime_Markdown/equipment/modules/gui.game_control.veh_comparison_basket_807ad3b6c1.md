# gui.game_control.veh_comparison_basket

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.veh_comparison_basket
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:33

## Objects

### gui.game_control.veh_comparison_basket

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/veh_comparison_basket.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CONFIGURATION_TYPES", 
    "CrewTypes", 
    "EQUIPMENT_TYPES", 
    "Event", 
    "FileLocalCache", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "IVehicleComparisonBasket", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_VEHICLES_TO_COMPARE_COUNT", 
    "PostProgressionCompletion", 
    "PostProgressionItem", 
    "REQ_CRITERIA", 
    "SM_TYPE", 
    "SoftException", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "VehComparisonBasket", 
    "Vehicle", 
    "VehicleDescr", 
    "VehicleState", 
    "_COMPARE_INVALID_CRITERIA", 
    "_ChangedData", 
    "_DEF_SHELL_INDEX", 
    "_ErrorNotification", 
    "_VehCmpCache", 
    "_VehCompareData", 
    "_getVehicleEquipment", 
    "_indexCanBePerformed", 
    "_isCmpEpicVehicle", 
    "_makeStrCD", 
    "_operationLocked", 
    "_removeVehicleCamouflages", 
    "absolute_import", 
    "chain", 
    "deepcopy", 
    "dependency", 
    "getCrewSkills", 
    "getInstalledModulesCDs", 
    "getStockCrewSkills", 
    "getValidVehicleCDForNationChange", 
    "getVehicleCriteriaForComparing", 
    "isValidVehicleForComparing", 
    "itervalues", 
    "lrange", 
    "map", 
    "namedtuple", 
    "range", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** File System and Packages, User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.ILobbyContext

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

### gui.game_control.veh_comparison_basket.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.veh_comparison_basket.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.veh_comparison_basket.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.veh_comparison_basket.MAX_VEHICLES_TO_COMPARE_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.veh_comparison_basket.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionCompletion"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.veh_comparison_basket.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.game_control.veh_comparison_basket.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.game_control.veh_comparison_basket.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.game_control.veh_comparison_basket.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.game_control.veh_comparison_basket.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.game_control.veh_comparison_basket.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.game_control.veh_comparison_basket.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.game_control.veh_comparison_basket.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket._COMPARE_INVALID_CRITERIA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket._operationLocked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.game_control.veh_comparison_basket.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.veh_comparison_basket.getVehicleCriteriaForComparing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.veh_comparison_basket.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.game_control.veh_comparison_basket.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_comparison_basket.map"
}

**Additional Topics:** User Interface, Maps and Environment

## Relationships

- gui.game_control.veh_comparison_basket.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.map - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.map.next (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache._onRead (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache.read (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache.write (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache._getCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.FileLocalCache._setCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.PostProgressionCompletion - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.typeDescr (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasTurrets (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.roleLabel (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.radio (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.lastCrew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._getShortInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isGroupReady (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.roleActions (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.consumables (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.settings (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.gun (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.initCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAnchors (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.clanLock (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.optDevices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.postProgression (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.tags (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._buildCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.searchableUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isSelected (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.mayRent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.miscAttrs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.setOutfits (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isEvent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isPurchased (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.chassis (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.bonuses (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._compare (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.buyPrices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.canSell (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isWotPlus (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.turret (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isInBattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.lock (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isCollectible (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.type (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.engine (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isInUnit (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.iconContour (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.battleBoosters (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.repairCost (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.setupLayouts (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getMechanics (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.discountPercentage (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasConsumables (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isScout (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.restorePrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.longUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isXPToTman (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.setCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasStyle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.typeUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.clearCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.mayPurchase (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isFavorite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.iconSmall (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasLockMode (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isObserver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.unlockedBy (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.canTradeIn (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isExternalRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isBroken (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.crew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRented (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isSecret (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentCompensation (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.name (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.level (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.canTradeOff (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getRentPackage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isPremium (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.groupIDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTelecom (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isUnique (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.health (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.invID (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRentable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasShells (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._getDescriptor (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isFullyElite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.modules (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.outfits (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.iconUnique (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.minRentDuration (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getShopIcon (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.xp (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.shells (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isDisabled (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.mayRestore (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isCrewFull (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._mayPurchase (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isAlive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.compactDescr (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.battleAbilities (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isElite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.fuelTank (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.fullDescription (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentPackages (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.copyCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.crewIndices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._sortByType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.hasCrew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.modelState (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.role (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isModeHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.minRentPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.icon (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.userName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.installPostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.shortUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.chain - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.chain.from_iterable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.chain - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.chain.next (Runtime class dictionary)
- gui.game_control.veh_comparison_basket - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.setState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.clone (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehicleState.features (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.addFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.getDefaultState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.removePair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.toActionCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.removeUnlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.isEmpty (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.hasFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.setPair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.isUnlocked (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.toRawData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.addUnlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehicleState.unlocks (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.getPair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehicleState.pairs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.removeFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState.clean (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._VehCmpCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCmpCache._getCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCmpCache.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCmpCache.getData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCmpCache._setCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.game_control.veh_comparison_basket.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket._VehCompareData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvBattleBoost (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setIsInInventory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.invHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setSelectedShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewLvl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getStockVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInvVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getVehicleStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInventoryShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getNoEquipmentLayout (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setRentalIsOver (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getSelectedShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.hasBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInvPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInvBattleBoost (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.isInInventory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getStockEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__getVehicleType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.clone (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getVehicleCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setVehicleStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.isRentalOver (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.hasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInvEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.isFromCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInvDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__addBuiltInEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setInvPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewLvl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.getConfigurationType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._VehCompareData.setHasBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IItemsCache.items (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IItemsCache.update (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IItemsCache.init (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IVehicleComparisonBasket (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.isFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._createCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updatePostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.fini (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__applyChanges (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__canBeAdded (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._createVehCompareData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onServerSettingChanged (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._applyVehiclesFromCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeHandlers (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.onConnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onCacheResync (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyInited (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__initHandlers (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onVehiclesCacheRead (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.writeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket._getVehiclesIterator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyStarted (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.CONFIGURATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._ChangedData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._ChangedData._make (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket._ChangedData.addedIDXs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._ChangedData._replace (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket._ChangedData._asdict (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket._ChangedData.isFullChanged (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket._ChangedData.addedCDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket._ChangedData.removedIDXs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket._ChangedData.removedCDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.veh_comparison_basket - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.game_control.veh_comparison_basket.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.range - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.range.count (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.range - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.range.index (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.range - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.range.stop (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.range.start (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range - **DECLARES_PROPERTY** -> gui.game_control.veh_comparison_basket.range.step (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_comparison_basket.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.veh_comparison_basket - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)