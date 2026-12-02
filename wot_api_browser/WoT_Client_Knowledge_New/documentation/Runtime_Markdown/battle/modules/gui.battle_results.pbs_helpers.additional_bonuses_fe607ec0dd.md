# gui.battle_results.pbs_helpers.additional_bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.pbs_helpers.additional_bonuses
- **Objects:** 128
- **Updated:** 2026-12-02 11:04:31

## Objects

### gui.battle_results.pbs_helpers.additional_bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/pbs_helpers/additional_bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT_STATUS_TO_BRPS", 
    "BRPS", 
    "FACTOR_VALUE", 
    "IBattleResultsService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_TYPE", 
    "PremiumXpBonusRestriction", 
    "_ADDITIONAL_BONUS_AVAILABLE_STATUSES", 
    "_CAPS", 
    "dependency", 
    "getAccountStatusToBRPS", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusDiff", 
    "getAdditionalXpBonusStatus", 
    "getLeftAdditionalBonus", 
    "hasAdditionalXPPromoData", 
    "isAddXpBonusStatusAcceptable", 
    "isAdditionalXpBonusAvailable", 
    "isGoldPiggyBankAvailaible", 
    "isWotPlusBonusEnabledInConfig", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.BRPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PLUS_EARNINGS", 
    "PLUS_INFO", 
    "PLUS_YOU_ROCK", 
    "PREMIUM_ADVERTISING", 
    "PREMIUM_BONUS", 
    "PREMIUM_EARNINGS", 
    "PREMIUM_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.FACTOR_VALUE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDITIONAL_BONUS_ONE_FACTOR", 
    "ADDITIONAL_BONUS_ZERO_FACTOR", 
    "BASE_CREDITS_FACTOR", 
    "BASE_TMEN_XP_FACTOR", 
    "BASE_XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext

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

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction._member_type_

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
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.additional_bonuses._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.getAccountStatusToBRPS

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.getAdditionalXPFactor10FromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.getAdditionalXpBonusDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.getAdditionalXpBonusStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.getLeftAdditionalBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.hasAdditionalXPPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.isAddXpBonusStatusAcceptable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, _, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.isAdditionalXpBonusAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.isGoldPiggyBankAvailaible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.additional_bonuses.isWotPlusBonusEnabledInConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.PremiumXpBonusRestriction._member_type_ (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.BRPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses._CAPS.init (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses._CAPS.get (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses._CAPS.check (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.FACTOR_VALUE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.additional_bonuses - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.additional_bonuses.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)