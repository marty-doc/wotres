# gui.prb_control.items.prb_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.items.prb_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:45

## Objects

### gui.prb_control.items.prb_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/prb_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BadgesHelper", 
    "ILobbyContext", 
    "OVERRIDDEN_BADGE", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_PLAYERS_SORT_TYPES", 
    "PREBATTLE_TEAM_STATE", 
    "PlayerPrbInfo", 
    "PlayersStateStats", 
    "PrbPropsInfo", 
    "SortKey", 
    "TeamStateInfo", 
    "Vehicle", 
    "_PREBATTLE_PLAYERS_SORT_KEYS", 
    "_PrebattlePalyersByStateSortKey", 
    "_PrebattlePlayersByNameSortKey", 
    "_PrebattlePlayersByVehicleSortKey", 
    "_PrebattlePlayersObserversToBottomSortKey", 
    "_PrebattlePlayersRegularSortKey", 
    "_PrebattlePlayersSortKey", 
    "cmp", 
    "dependency", 
    "getAccountDatabaseID", 
    "getOrderByVehicleClass", 
    "getPlayerID", 
    "getPlayersSortKey", 
    "namedtuple"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.ILobbyContext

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

### gui.prb_control.items.prb_items.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.items.prb_items.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.items.prb_items.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.items.prb_items.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.prb_items.PREBATTLE_ACCOUNT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.PREBATTLE_PLAYERS_SORT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BY_PLAYER_NAME", 
    "BY_STATE", 
    "BY_VEHICLE", 
    "OBSERVERS_TO_BOTTOM", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.PREBATTLE_TEAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LOCKED", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.PlayersStateStats

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PlayersStateStats(notReadyCount, haveInBattle, playersCount, limitMaxCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "haveInBattle", 
    "limitMaxCount", 
    "notReadyCount", 
    "playersCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.PlayersStateStats._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.PlayersStateStats._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PlayersStateStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.PlayersStateStats._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PlayersStateStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.PlayersStateStats.haveInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.PrbPropsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "battlesCount", 
    "createTime", 
    "getBattlesScore", 
    "teamsPositions", 
    "wins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.PrbPropsInfo.getBattlesScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.PrbPropsInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items.SortKey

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

### gui.prb_control.items.prb_items.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.SortKey"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.TeamStateInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isInQueue", 
    "isLocked", 
    "isNotReady", 
    "isReady", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.TeamStateInfo.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.prb_items.TeamStateInfo.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.TeamStateInfo.isNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.TeamStateInfo.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.Vehicle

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

### gui.prb_control.items.prb_items.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.prb_control.items.prb_items.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.prb_control.items.prb_items.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.prb_items.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.prb_items.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.items.prb_items.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.items.prb_items.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.items.prb_items.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.prb_control.items.prb_items.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.items.prb_items.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.items.prb_items.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.prb_control.items.prb_items.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.items.prb_items.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.prb_control.items.prb_items.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_playerNameComparator", 
    "_vehicleTypeComparator", 
    "player"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey._playerNameComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, player, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey._vehicleTypeComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, player, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.items.prb_items.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.getPlayerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.items.prb_items.PREBATTLE_PLAYERS_SORT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey - **INHERITS** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.type (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.name (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.level (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.health (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.role (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.items.prb_items.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.SortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.SortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items.PrbPropsInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.PrbPropsInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PrbPropsInfo.getBattlesScore (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.items.prb_items.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey - **INHERITS** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey._playerNameComparator (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey._vehicleTypeComparator (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey - **INHERITS** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey - **INHERITS** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.TeamStateInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.TeamStateInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.TeamStateInfo.isLocked (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.TeamStateInfo.isNotReady (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey - **INHERITS** -> gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey - **DECLARES_METHOD** -> gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayersStateStats._make (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayersStateStats._replace (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayersStateStats._asdict (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.PlayersStateStats.haveInBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.PlayersStateStats.notReadyCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.PlayersStateStats.playersCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats - **DECLARES_PROPERTY** -> gui.prb_control.items.prb_items.PlayersStateStats.limitMaxCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.PlayerPrbInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_items.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.items.prb_items.OVERRIDDEN_BADGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)