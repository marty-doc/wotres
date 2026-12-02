# gui.battle_results.components.details

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.details
- **Objects:** 288
- **Updated:** 2026-12-02 11:04:27

## Objects

### gui.battle_results.components.details

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/details.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "BRCredits", 
    "BRCrystal", 
    "BRXp", 
    "BaseCreditsBlock", 
    "BaseXPBlock", 
    "CrystalDetailsBlock", 
    "Currency", 
    "GainCreditsInBattleItem", 
    "GainCreditsValueInBattleItem", 
    "GainCrystalInBattleItem", 
    "GainCrystalValueInBattleItem", 
    "GainXPInBattleItem", 
    "GainXPValueInBattleItem", 
    "IBattleResultsService", 
    "IGR_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "MoneyDetailsBlock", 
    "PREMIUM_TYPE", 
    "PremiumBonusDetailsBlock", 
    "PremiumCreditsBlock", 
    "PremiumXPBlock", 
    "PremiumXpBonusRestriction", 
    "R", 
    "TOOLTIPS", 
    "TotalBRReward", 
    "TotalCrystalDetailsBlock", 
    "TotalMoneyDetailsBlock", 
    "TotalXPDetailsBlock", 
    "XPDetailsBlock", 
    "XPTitleBlock", 
    "XPTitleTooltipBlock", 
    "_CAPS", 
    "_EconomicsDetailsBlock", 
    "_GainResourceInBattleItem", 
    "_TotalEconomicsDetailsBlock", 
    "backport", 
    "base", 
    "convertFactorToPercent", 
    "dependency", 
    "first", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusStatus", 
    "getCreditsToShow", 
    "getIntegralFormat", 
    "getLeftAdditionalBonus", 
    "i18n", 
    "icons", 
    "isGoldPiggyBankAvailaible", 
    "isWotPlusBonusEnabledInConfig", 
    "makeHtmlString", 
    "makeImageTag", 
    "makeTooltip", 
    "operator", 
    "premacc_helpers", 
    "style", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.BRCredits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details.TotalBRReward"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.BRCrystal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details.TotalBRReward"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.BRXp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details.TotalBRReward"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.BaseCreditsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.BaseCreditsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.BaseCreditsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.BaseXPBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.BaseXPBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.BaseXPBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.CrystalDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CrystalDetailsBlock__addRecordField", 
    "_CrystalDetailsBlock__addTotalResults", 
    "_addRecord", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.details._EconomicsDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.CrystalDetailsBlock._CrystalDetailsBlock__addRecordField

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.CrystalDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.CrystalDetailsBlock._CrystalDetailsBlock__addTotalResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.CrystalDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.CrystalDetailsBlock._addRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, res, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.CrystalDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.CrystalDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.CrystalDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.Currency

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.GainCreditsInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.GainCreditsValueInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.GainCrystalInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.GainCrystalValueInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.GainXPInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.GainXPValueInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.details.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.IWotPlusController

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

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.details.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Logic

### gui.battle_results.components.details.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Logic

### gui.battle_results.components.details.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.details.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Vehicles, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Logic

### gui.battle_results.components.details.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.details.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.details.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.details.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.details.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.IWotPlusController"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_MoneyDetailsBlock__addAOGASFactor", 
    "_MoneyDetailsBlock__addAutoCompletion", 
    "_MoneyDetailsBlock__addBaseCredits", 
    "_MoneyDetailsBlock__addBattleResults", 
    "_MoneyDetailsBlock__addEventsMoney", 
    "_MoneyDetailsBlock__addPiggyBankInfo", 
    "_MoneyDetailsBlock__addReferralSystemFactor", 
    "_MoneyDetailsBlock__addSquadBonus", 
    "_MoneyDetailsBlock__addStatsItem", 
    "_MoneyDetailsBlock__addStatsItemIfExists", 
    "_MoneyDetailsBlock__addTotalResults", 
    "_MoneyDetailsBlock__addViolationPenalty", 
    "_MoneyDetailsBlock__addWotPlusBattleBonusCredits", 
    "_MoneyDetailsBlock__addWotPlusProboostBonusCredits", 
    "_MoneyDetailsBlock__intermediateTotalRecords", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.details._EconomicsDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addAOGASFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addAutoCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, additionalRecords, creditsRecord, goldRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addBaseCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseRecords, premiumRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseRecords, premiumRecords, goldRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addEventsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseCredits, premiumCredits, goldRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addPiggyBankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, premiumRecords, additionalRecords, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addReferralSystemFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseCredits, premiumCredits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addSquadBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseRecords, premiumRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addStatsItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, baseRecords, premiumRecords, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addStatsItemIfExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addTotalResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseCredits, premiumCredits, goldRecords, additionalRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addViolationPenalty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addWotPlusBattleBonusCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseRecords, premiumRecords, baseCreditsWithWotPlus, premiumCreditsWithWotPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addWotPlusProboostBonusCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseCredits, premiumCredits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.MoneyDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.MoneyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PREMIUM_TYPE"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PREMIUM_TYPE"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_PremiumBonusDetailsBlock__arenaBonusType", 
    "_PremiumBonusDetailsBlock__arenaUniqueID", 
    "_PremiumBonusDetailsBlock__battleResults", 
    "_PremiumBonusDetailsBlock__getAddXPBonusIcon", 
    "_PremiumBonusDetailsBlock__getAdditionalBonusLeftStr", 
    "_PremiumBonusDetailsBlock__getBonusLeftStr", 
    "_PremiumBonusDetailsBlock__getDetailsLinkStr", 
    "_PremiumBonusDetailsBlock__getIsApplied", 
    "_PremiumBonusDetailsBlock__getPremiumAndPlusExhaustedStr", 
    "_PremiumBonusDetailsBlock__getWotPlusBonusEarningsStr", 
    "_PremiumBonusDetailsBlock__isBonusAvailable", 
    "_PremiumBonusDetailsBlock__isPersonalTeamWin", 
    "_PremiumBonusDetailsBlock__itemsCache", 
    "_PremiumBonusDetailsBlock__lobbyContext", 
    "_PremiumBonusDetailsBlock__setAppliedState", 
    "_PremiumBonusDetailsBlock__setBaseState", 
    "_PremiumBonusDetailsBlock__setBlockedByArenaType", 
    "_PremiumBonusDetailsBlock__setBlockedByCrew", 
    "_PremiumBonusDetailsBlock__setBlockedByVehicle", 
    "_PremiumBonusDetailsBlock__setBlockedByXPToTman", 
    "_PremiumBonusDetailsBlock__setBonusLeft", 
    "_PremiumBonusDetailsBlock__setExcludedState", 
    "_PremiumBonusDetailsBlock__setLostBattleState", 
    "_PremiumBonusDetailsBlock__setShowButtonState", 
    "_PremiumBonusDetailsBlock__updateStatus", 
    "_PremiumBonusDetailsBlock__vehicleCD", 
    "_PremiumBonusDetailsBlock__wotPlusController", 
    "_PremiumBonusDetailsBlock__xpFactor", 
    "additionalBonusLeft", 
    "bonusIcon", 
    "bonusLeft", 
    "description", 
    "detailsLink", 
    "getVO", 
    "hasWotPlus", 
    "hasWotPremium", 
    "premiumAndPlusExhausted", 
    "setRecord", 
    "statusBonusLabel", 
    "statusBonusTooltip", 
    "wotPlusBonusLeft", 
    "xpValue"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getAddXPBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, multiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getAdditionalBonusLeftStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hasPremiumPlus, hasWotPlus, isWotPlusBonusEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getBonusLeftStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (applyAdditionalXPCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getDetailsLinkStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hasPremiumPlus, hasWotPlus, isWotPlusBonusEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getIsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getPremiumAndPlusExhaustedStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getWotPlusBonusEarningsStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (applyWoTPlusAdditionalXPCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setAppliedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBaseState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByXPToTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBonusLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setExcludedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setLostBattleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setShowButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.additionalBonusLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.bonusIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.bonusLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.detailsLink

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.hasWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.hasWotPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.premiumAndPlusExhausted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.statusBonusLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.statusBonusTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.wotPlusBonusLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumBonusDetailsBlock.xpValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.details.PremiumBonusDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumCreditsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.PremiumCreditsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumCreditsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.PremiumXPBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumXPBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumXPBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumXpBonusRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "DEPRECATEDRESULTS", 
    "FASTEREDUCATIONCREWACTIVE", 
    "FASTEREDUCATIONCREWNOTACTIVE", 
    "INVALIDBATTLETYPE", 
    "ISAPPLIED", 
    "ISNOTVICTORY", 
    "NOCREW", 
    "NORESTRICTION", 
    "NOTAPPLYINGERROR", 
    "NOVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.details.PremiumXpBonusRestriction._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.PremiumXpBonusRestriction"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.details.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.details.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.details.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TOOLTIPS"
}

### gui.battle_results.components.details.TotalBRReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TotalBRReward__record", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.TotalBRReward._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TotalBRReward"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.TotalCrystalDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TotalCrystalDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.TotalCrystalDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TotalMoneyDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._TotalEconomicsDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.TotalXPDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._TotalEconomicsDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_XPDetailsBlock__addAdditionalXPBonus", 
    "_XPDetailsBlock__addBaseXPs", 
    "_XPDetailsBlock__addBoosterXPs", 
    "_XPDetailsBlock__addComplexXPsItem", 
    "_XPDetailsBlock__addComplexXPsItemIfExists", 
    "_XPDetailsBlock__addDailyXPFactor", 
    "_XPDetailsBlock__addEventXPs", 
    "_XPDetailsBlock__addFreeXPsItem", 
    "_XPDetailsBlock__addFreeXPsItemIfExists", 
    "_XPDetailsBlock__addIGRFactor", 
    "_XPDetailsBlock__addReferralSystemFactor", 
    "_XPDetailsBlock__addSquadXPDetails", 
    "_XPDetailsBlock__addTotalResults", 
    "_XPDetailsBlock__addWotPlusBattleBonusXPs", 
    "_XPDetailsBlock__addWotPlusProboostBonusXPs", 
    "_XPDetailsBlock__addXPsItem", 
    "_XPDetailsBlock__addXPsItemIfExists", 
    "_XPDetailsBlock__addXPsViolationPenalty", 
    "_XPDetailsBlock__getFormattedColumnsWithFreeXP", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.details._EconomicsDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addAdditionalXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP, baseFreeXP, premiumFreeXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addBaseXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP, baseFreeXP, premiumFreeXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addBoosterXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP, baseFreeXP, premiumFreeXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addComplexXPsItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addComplexXPsItemIfExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, baseXP, premiumXP, baseFreeXP, premiumFreeXP, xpRecord, freeXPRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addEventXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP, baseFreeXP, premiumFreeXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addFreeXPsItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, baseFreeXP, premiumFreeXP, freeXPRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addFreeXPsItemIfExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, baseFreeXP, premiumFreeXP, freeXPRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addIGRFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addReferralSystemFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addSquadXPDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseXP, premiumXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addTotalResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addWotPlusBattleBonusXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addWotPlusProboostBonusXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseFreeXP, baseXP, premiumFreeXP, premiumXP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsItemIfExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, baseXP, premiumXP, xpRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsViolationPenalty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__getFormattedColumnsWithFreeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (factors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPTitleBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPTitleBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPTitleBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPTitleTooltipBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.XPTitleTooltipBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details.XPTitleTooltipBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._EconomicsDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_addAOGASFactor", 
    "_addEmptyRow", 
    "_addStatsRow", 
    "_lobbyContext", 
    "_wotPlusCtrl", 
    "canResourceBeFaded", 
    "hasAnyPremium", 
    "igrType", 
    "isWotPlus", 
    "penaltyDetails", 
    "premiumMask"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._EconomicsDetailsBlock._addAOGASFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._EconomicsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._EconomicsDetailsBlock._addEmptyRow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._EconomicsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._EconomicsDetailsBlock._addStatsRow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._EconomicsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._GainResourceInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GainResourceInBattleItem__method", 
    "_GainResourceInBattleItem__records", 
    "_GainResourceInBattleItem__styler", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.details._GainResourceInBattleItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._GainResourceInBattleItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.details._TotalEconomicsDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TotalEconomicsDetailsBlock__blockClass", 
    "_TotalEconomicsDetailsBlock__iteratorName", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details._TotalEconomicsDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.details._TotalEconomicsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.convertFactorToPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.getAdditionalXPFactor10FromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.getAdditionalXpBonusStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.getCreditsToShow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.details.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.getLeftAdditionalBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.isGoldPiggyBankAvailaible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.isWotPlusBonusEnabledInConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.details.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.makeImageTag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.details.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.details.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.level (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.battle_results.components.details.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.details.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.battle_results.components.details._EconomicsDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details._EconomicsDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details._EconomicsDetailsBlock._addStatsRow (Runtime class dictionary)
- gui.battle_results.components.details._EconomicsDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details._EconomicsDetailsBlock._addEmptyRow (Runtime class dictionary)
- gui.battle_results.components.details._EconomicsDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details._EconomicsDetailsBlock._addAOGASFactor (Runtime class dictionary)
- gui.battle_results.components.details.GainCrystalValueInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details.TotalXPDetailsBlock - **INHERITS** -> gui.battle_results.components.details._TotalEconomicsDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.details - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_results.components.details - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.details.BaseCreditsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.BaseCreditsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.BaseCreditsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.PremiumCreditsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.PremiumCreditsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumCreditsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_results.components.details.GainCreditsInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details - **IMPORTS** -> gui.impl.lobby.premacc.premacc_helpers (Runtime module namespace reference)
- gui.battle_results.components.details.XPTitleTooltipBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.XPTitleTooltipBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPTitleTooltipBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.details - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.battle_results.components.details.CrystalDetailsBlock - **INHERITS** -> gui.battle_results.components.details._EconomicsDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.details.CrystalDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.CrystalDetailsBlock._CrystalDetailsBlock__addRecordField (Runtime class dictionary)
- gui.battle_results.components.details.CrystalDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.CrystalDetailsBlock._CrystalDetailsBlock__addTotalResults (Runtime class dictionary)
- gui.battle_results.components.details.CrystalDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.CrystalDetailsBlock._addRecord (Runtime class dictionary)
- gui.battle_results.components.details.CrystalDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.CrystalDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **INHERITS** -> gui.battle_results.components.details._EconomicsDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addStatsItemIfExists (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addWotPlusBattleBonusCredits (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addStatsItem (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addWotPlusProboostBonusCredits (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addAOGASFactor (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addViolationPenalty (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addReferralSystemFactor (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addAutoCompletion (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addTotalResults (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addSquadBonus (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addEventsMoney (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addBattleResults (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addBaseCredits (Runtime class dictionary)
- gui.battle_results.components.details.MoneyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.MoneyDetailsBlock._MoneyDetailsBlock__addPiggyBankInfo (Runtime class dictionary)
- gui.battle_results.components.details - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.details.TotalBRReward - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.details.TotalBRReward - **DECLARES_METHOD** -> gui.battle_results.components.details.TotalBRReward._convert (Runtime class dictionary)
- gui.battle_results.components.details - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.components.details.GainXPInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.details.GainCreditsValueInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.components.details.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.details.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.components.details.PremiumXpBonusRestriction - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_results.components.details.PremiumXpBonusRestriction - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumXpBonusRestriction._member_type_ (Runtime class dictionary)
- gui.battle_results.components.details.TotalCrystalDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.TotalCrystalDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.TotalCrystalDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.details.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.components.details.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.details.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.details.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.details.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.components.details.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.details.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.components.details.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.details.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.components.details.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.details.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.components.details.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.details.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.components.details.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.details.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.components.details._CAPS - **DECLARES_METHOD** -> gui.battle_results.components.details._CAPS.init (Runtime class dictionary)
- gui.battle_results.components.details._CAPS - **DECLARES_METHOD** -> gui.battle_results.components.details._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.components.details._CAPS - **DECLARES_METHOD** -> gui.battle_results.components.details._CAPS.get (Runtime class dictionary)
- gui.battle_results.components.details._CAPS - **DECLARES_METHOD** -> gui.battle_results.components.details._CAPS.check (Runtime class dictionary)
- gui.battle_results.components.details._CAPS - **DECLARES_METHOD** -> gui.battle_results.components.details._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **INHERITS** -> gui.battle_results.components.details._EconomicsDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addWotPlusProboostBonusXPs (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addFreeXPsItem (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addSquadXPDetails (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addDailyXPFactor (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addWotPlusBattleBonusXPs (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addBaseXPs (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addComplexXPsItemIfExists (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__getFormattedColumnsWithFreeXP (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsItem (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addEventXPs (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addReferralSystemFactor (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addIGRFactor (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addFreeXPsItemIfExists (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsItemIfExists (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addTotalResults (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addXPsViolationPenalty (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addBoosterXPs (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addAdditionalXPBonus (Runtime class dictionary)
- gui.battle_results.components.details.XPDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPDetailsBlock._XPDetailsBlock__addComplexXPsItem (Runtime class dictionary)
- gui.battle_results.components.details.BRXp - **INHERITS** -> gui.battle_results.components.details.TotalBRReward (Runtime class __bases__)
- gui.battle_results.components.details.BRCrystal - **INHERITS** -> gui.battle_results.components.details.TotalBRReward (Runtime class __bases__)
- gui.battle_results.components.details.TotalMoneyDetailsBlock - **INHERITS** -> gui.battle_results.components.details._TotalEconomicsDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.details.GainCrystalInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.premiumAndPlusExhausted (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getAdditionalBonusLeftStr (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getAddXPBonusIcon (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.xpValue (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getBonusLeftStr (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.additionalBonusLeft (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getWotPlusBonusEarningsStr (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBaseState (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setLostBattleState (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.bonusLeft (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByCrew (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByArenaType (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__updateStatus (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByVehicle (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getIsApplied (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBonusLeft (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setShowButtonState (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.detailsLink (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.bonusIcon (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.statusBonusTooltip (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.description (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getDetailsLinkStr (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.wotPlusBonusLeft (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__getPremiumAndPlusExhaustedStr (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setAppliedState (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.statusBonusLabel (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setBlockedByXPToTman (Runtime class dictionary)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.hasWotPremium (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.details.PremiumBonusDetailsBlock.hasWotPlus (Runtime property descriptor)
- gui.battle_results.components.details.PremiumBonusDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumBonusDetailsBlock._PremiumBonusDetailsBlock__setExcludedState (Runtime class dictionary)
- gui.battle_results.components.details._GainResourceInBattleItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.details._GainResourceInBattleItem - **DECLARES_METHOD** -> gui.battle_results.components.details._GainResourceInBattleItem._convert (Runtime class dictionary)
- gui.battle_results.components.details.XPTitleBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.XPTitleBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.XPTitleBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.components.details.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.components.details.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.components.details.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.components.details.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.components.details.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.components.details.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.components.details.GainXPValueInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- gui.battle_results.components.details.BaseXPBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.BaseXPBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.BaseXPBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.details.Currency - **DECLARES_METHOD** -> gui.battle_results.components.details.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_results.components.details.Currency - **DECLARES_METHOD** -> gui.battle_results.components.details.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_results.components.details.Currency - **DECLARES_METHOD** -> gui.battle_results.components.details.Currency.convertExternal (Runtime class dictionary)
- gui.battle_results.components.details.BRCredits - **INHERITS** -> gui.battle_results.components.details.TotalBRReward (Runtime class __bases__)
- gui.battle_results.components.details._TotalEconomicsDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details._TotalEconomicsDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.details._TotalEconomicsDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.PremiumXPBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.details.PremiumXPBlock - **DECLARES_METHOD** -> gui.battle_results.components.details.PremiumXPBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.details.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.details.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.details.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.details.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)