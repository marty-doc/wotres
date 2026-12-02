# gui.battle_results.reusable.economics_records

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_results.reusable.economics_records
- **Objects:** 241
- **Updated:** 2026-12-02 11:04:40

## Objects

### gui.battle_results.reusable.economics_records

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/economics_records.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "Currency", 
    "EconomicsRecordsChains", 
    "FACTOR_VALUE", 
    "ILobbyContext", 
    "IRestBonusController", 
    "IWotPlusController", 
    "LOG_ERROR", 
    "PREMIUM_TYPE", 
    "RECORD_DB_IDS", 
    "SubscriptionSettingsStorage", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "WotPlusTier", 
    "_AdditionalRecords", 
    "_CAPS", 
    "_CreditsReplayRecords", 
    "_CrystalRecords", 
    "_DEFAULT_FACTORS", 
    "_FreeXPReplayRecords", 
    "_TmenXPRecordsChains", 
    "_XPReplayRecords", 
    "_applyRestBonusToDaily", 
    "_getPremiumBonusFactor", 
    "_updateAdditionalFactorFromReplay", 
    "dependency", 
    "getRestBonusData", 
    "itertools", 
    "records"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.Currency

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

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.battle_results.reusable.economics_records.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.reusable.economics_records.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.battle_results.reusable.economics_records.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "_EconomicsRecordsChains__buildCreditsReplayForPremType", 
    "_EconomicsRecordsChains__buildCreditsReplayForWotPlus", 
    "_EconomicsRecordsChains__buildFreeXPReplayForWotPlus", 
    "_EconomicsRecordsChains__buildXPReplayForWotPlus", 
    "_EconomicsRecordsChains__getPremiumSquadCreditsFactor", 
    "_EconomicsRecordsChains__getWotPlusFactor", 
    "_EconomicsRecordsChains__isPremCreditsBonusEnabled", 
    "_EconomicsRecordsChains__isPremXpBonusEnabled", 
    "_EconomicsRecordsChains__updatePremiumXPFactor", 
    "_addCrystalResults", 
    "_addMoneyResults", 
    "_addXPResults", 
    "_additionalRecords", 
    "_baseCredits", 
    "_baseCreditsWithWotPlus", 
    "_baseFreeXP", 
    "_baseFreeXPAdd", 
    "_baseFreeXPAddWithWotPlus", 
    "_baseFreeXPWithWotPlus", 
    "_baseXP", 
    "_baseXPAdd", 
    "_baseXPAddWithWotPlus", 
    "_baseXPWithWotPlus", 
    "_crystal", 
    "_crystalDetails", 
    "_goldRecords", 
    "_premiumCredits", 
    "_premiumCreditsWithWotPlus", 
    "_premiumFreeXP", 
    "_premiumFreeXPAdd", 
    "_premiumFreeXPAddWithWotPlus", 
    "_premiumFreeXPWithWotPlus", 
    "_premiumPlusCredits", 
    "_premiumPlusCreditsWithWotPlus", 
    "_premiumPlusFreeXP", 
    "_premiumPlusFreeXPAdd", 
    "_premiumPlusFreeXPAddWithWotPlus", 
    "_premiumPlusFreeXPWithWotPlus", 
    "_premiumPlusXP", 
    "_premiumPlusXPAdd", 
    "_premiumPlusXPAddWithWotPlus", 
    "_premiumPlusXPWithWotPlus", 
    "_premiumXP", 
    "_premiumXPAdd", 
    "_premiumXPAddWithWotPlus", 
    "_premiumXPWithWotPlus", 
    "_tmenXPRecordsChains", 
    "addResults", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getCreditsDiff", 
    "getCrystalDetails", 
    "getCrystalRecords", 
    "getMoneyRecords", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getTmenXPRecords", 
    "getXPDiff", 
    "getXPRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPremiumType, results, replay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPremiumType, results, replay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, replay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHighScope, results, replay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Store and Purchases

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addCrystalResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, connector, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addMoneyResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, connector, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addXPResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, connector, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.addResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseCreditsRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCreditsDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getMoneyRecords

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumCreditsRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Store and Purchases

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPAddRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getTmenXPRecords

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPRecords

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.FACTOR_VALUE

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

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.ILobbyContext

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

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.battle_results.reusable.economics_records.IRestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IRestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_results.reusable.economics_records.IRestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_results.reusable.economics_records.IRestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_results.reusable.economics_records.IWotPlusController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_results.reusable.economics_records.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.battle_results.reusable.economics_records.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_results.reusable.economics_records.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_results.reusable.economics_records.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_results.reusable.economics_records.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.battle_results.reusable.economics_records.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.battle_results.reusable.economics_records.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_results.reusable.economics_records.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE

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

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.PREMIUM_TYPE"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.PREMIUM_TYPE"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getCurrentTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getEnabledTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getFeatureAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getSpecificTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAllProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBadgesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getEnabledBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExcludedMapsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getGoldReserveGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleType, battleModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostBonusFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProductCodesForTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getTierAvailableFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Resources and Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProductEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.iterTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.reverseIterTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.updateTierID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.reusable.economics_records.ValueReplay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__addCoeffImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initial, value, coeff, op)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__checkParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__getFactorValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAdd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAddCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opMul

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSub

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSubCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__setInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording, Security and Validation

### gui.battle_results.reusable.economics_records.ValueReplay.addMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.applyFactorToTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.getDiffForTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seekForTagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.makeStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (op, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.parseStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.recordName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.subMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.tag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplay.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__splitName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector.index

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector.indexToNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector.makeIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramIndex, paramSubIndex, secondParamIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.ValueReplayConnector.parseIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._AdditionalRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.RawRecords"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS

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

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._CreditsReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._CreditsReplayRecords._getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._CreditsReplayRecords"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._CrystalRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.RawRecords"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._FreeXPReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._FreeXPReplayRecords._getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._FreeXPReplayRecords"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_TmenXPRecordsChains__baseTmenXP", 
    "_TmenXPRecordsChains__baseTmenXPAdd", 
    "_TmenXPRecordsChains__isPremTmenXpBonuxEnabled", 
    "_TmenXPRecordsChains__premiumPlusTmenXP", 
    "_TmenXPRecordsChains__premiumPlusTmenXPAdd", 
    "_TmenXPRecordsChains__premiumTmenXP", 
    "_TmenXPRecordsChains__premiumTmenXPAdd", 
    "_TmenXPRecordsChains__updatePremiumXPFactor", 
    "addResults", 
    "getRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains._TmenXPRecordsChains__updatePremiumXPFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains.addResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, connector, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains.getRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, premiumType, addBonusApplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._XPReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._XPReplayRecords._getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.economics_records._XPReplayRecords"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records._applyRestBonusToDaily

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.battle_results.reusable.economics_records._getPremiumBonusFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor, bonusCaps, isPremBonusEnabled)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.battle_results.reusable.economics_records._updateAdditionalFactorFromReplay

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.economics_records.getRestBonusData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questsProgress, restBonusQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- gui.battle_results.reusable.economics_records.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_PROPERTY** -> gui.battle_results.reusable.economics_records.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_PROPERTY** -> gui.battle_results.reusable.economics_records.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records - **IMPORTS** -> gui.battle_results.reusable.records (Runtime module namespace reference)
- gui.battle_results.reusable.economics_records._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CreditsReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._CreditsReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._CreditsReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector.index (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector.indexToNames (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector.makeIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplayConnector.parseIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._TmenXPRecordsChains.addResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._TmenXPRecordsChains.getRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._TmenXPRecordsChains._TmenXPRecordsChains__updatePremiumXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addXPResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addCrystalResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.addResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addMoneyResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalDetails (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.FACTOR_VALUE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.getDiffForTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_PROPERTY** -> gui.battle_results.reusable.economics_records.ValueReplay.recordName (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.tag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.unpack (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.subMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.addMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.applyFactorToTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ValueReplay.pack (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._XPReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._XPReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._XPReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._AdditionalRecords - **INHERITS** -> gui.battle_results.reusable.records.RawRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.Currency - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.Currency - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.Currency - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.Currency.convertExternal (Runtime class dictionary)
- gui.battle_results.reusable.economics_records - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.battle_results.reusable.economics_records - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.economics_records._CrystalRecords - **INHERITS** -> gui.battle_results.reusable.records.RawRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._FreeXPReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._FreeXPReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records._FreeXPReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.reusable.economics_records.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.reusable.economics_records.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.economics_records.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)