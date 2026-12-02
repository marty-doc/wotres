# gui.shared.utils.requesters.StatsRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.StatsRequester
- **Objects:** 325
- **Updated:** 2026-12-02 11:17:29

## Objects

### gui.shared.utils.requesters.StatsRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/StatsRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "Currency", 
    "DynamicMoney", 
    "ExtendedMoney", 
    "ILobbyContext", 
    "IStatsRequester", 
    "IWalletController", 
    "IWotPlusController", 
    "MIN_VEHICLE_LEVEL", 
    "Money", 
    "NationalGroupDataAccumulator", 
    "PremiumInfo", 
    "SPA_ATTRS", 
    "StatsRequester", 
    "_ADDITIONAL_XP_DATA_KEY", 
    "_ControllableXPData", 
    "absolute_import", 
    "dependency", 
    "iteritems", 
    "json", 
    "namedtuple", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.DynamicMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isDynCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isSpecCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "SPA", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getCacheValue", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isTeamKiller", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.SPA

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.accountDossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualBpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEquipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.additionalXPCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalWoTPlusXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.attributes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, XML and Game Configuration

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyAppliedAdditionalXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.denunciationsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dummySessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dynamicCurrencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.eliteVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeTankmenLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeVehiclesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getABGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDailyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDynamicMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevelByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMoneyExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getPlayTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyVehicleCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalVehicleLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.initialUnlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isAnonymousRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isEmergencyModeEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isResourcesConsumptionAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isSsrPlayEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.luiVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.money

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedRankedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.oldVehInvIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.piggyBank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.playLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.postProgressionXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.premiumInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.prestigeMilestonesAchieved

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.restrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.tankmenBerthsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.todayPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSellsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleTypeLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehiclesXPs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.StatsRequester.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.PremiumInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawPremiumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.SPA_ATTRS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANONYM_RESTRICTED", 
    "GOLFISH_BONUS_APPLIED", 
    "LOGGING_ENABLED", 
    "RSS", 
    "STEAM_ALLOW", 
    "USER_COUNTRY", 
    "toClientAttrs"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.SPA_ATTRS.toClientAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.SPA_ATTRS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "SPA", 
    "_preprocessValidData", 
    "_requestCache", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getTelecomBundleId", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isSubscriptionEnabled", 
    "isTeamKiller", 
    "lobbyContext", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs", 
    "wallet", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IStatsRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.SPA

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.StatsRequester.StatsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.accountDossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualBpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEquipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.additionalXPCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalWoTPlusXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.attributes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, XML and Game Configuration

### gui.shared.utils.requesters.StatsRequester.StatsRequester.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.StatsRequester.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyAppliedAdditionalXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.denunciationsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dummySessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dynamicCurrencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.eliteVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeTankmenLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeVehiclesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getABGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getDailyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getDynamicMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevelByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMoneyExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getPlayTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getTelecomBundleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyVehicleCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.globalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.globalVehicleLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.initialUnlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isAnonymousRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isEmergencyModeEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isResourcesConsumptionAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isSsrPlayEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isSubscriptionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.luiVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.money

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedRankedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.oldVehInvIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.piggyBank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.playLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.postProgressionXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.StatsRequester.StatsRequester.premiumInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.prestigeMilestonesAchieved

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.restrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.tankmenBerthsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.todayPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.StatsRequester.StatsRequester.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSellsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleTypeLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehiclesXPs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.StatsRequester._ADDITIONAL_XP_DATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_additionalXPCache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ControllableXPData(vehicleID, bonusType, extraXP, extraFreeXP, extraTmenXP, isXPToTMan, premMask, dailyXPFactor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusType", 
    "dailyXPFactor", 
    "extraFreeXP", 
    "extraTmenXP", 
    "extraXP", 
    "isXPToTMan", 
    "premMask", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ControllableXPData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ControllableXPData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraTmenXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.isXPToTMan

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.premMask

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.StatsRequester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.update (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.data (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.PremiumInfo.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.money (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.attributes (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.SPA (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.globalRating (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.playLimits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isSubscriptionEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getTelecomBundleId (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualGold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.entitlements (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.restrictions (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.StatsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator.get (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.SPA_ATTRS - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.SPA_ATTRS.toClientAttrs (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Currency.convertExternal (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getShortage (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.replace (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money._setValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.apply (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.iterallitems (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getNegative (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.hasMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.get (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.replaceAll (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.copy (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getPositive (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toAbs (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.makeMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money._Money__convert (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.isSet (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.currencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.exchange (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.makeFrom (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money._copy (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toNonNegative (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toDictsList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toSignDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.Money.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.items (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.toDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.Money.getSignValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.ExtendedMoney.xp (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.DynamicMoney.isDynCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.DynamicMoney.isSpecCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.DynamicMoney.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester - **IMPORTS** -> json (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.money (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.SPA (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalRating (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.playLimits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualGold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.entitlements (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.attributes (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.restrictions (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.vehicleID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData._make (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_METHOD** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.bonusType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.isXPToTMan (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraTmenXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester._ControllableXPData.premMask (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IWalletController.status (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IWalletController.isAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.StatsRequester.IWalletController.isSyncing (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)