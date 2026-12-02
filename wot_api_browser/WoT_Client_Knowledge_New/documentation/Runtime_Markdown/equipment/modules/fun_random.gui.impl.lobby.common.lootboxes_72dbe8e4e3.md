# fun_random.gui.impl.lobby.common.lootboxes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.common.lootboxes
- **Objects:** 163
- **Updated:** 2026-12-02 10:59:38

## Objects

### fun_random.gui.impl.lobby.common.lootboxes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/common/lootboxes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "CreditsBonus", 
    "CrystalBonus", 
    "Currency", 
    "FEP_CATEGORY", 
    "FunAssetPacksMixin", 
    "FunRandomLootBoxTokenBonusPacker", 
    "FunRandomLootBoxTypes", 
    "FunRandomLootBoxVehiclesBonusUIPacker", 
    "FunRandomLootbox", 
    "FunRandomRewardLootBoxTokenBonusPacker", 
    "GoldBonus", 
    "IItemsCache", 
    "LOOTBOX_TOKEN_PREFIX", 
    "Money", 
    "MultiAwardVehiclesBonusUIPacker", 
    "R", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "decimal_round", 
    "dependency", 
    "getNonQuestBonuses", 
    "iteritems", 
    "packLootboxRewards", 
    "packLootboxes", 
    "parseBonusesWithProbabilities", 
    "sortTokenFunc", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getWrappedEpicBonusList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FEP_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEPLootBoxes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomLootBoxTokenBonusPacker__isBoxAvailable", 
    "_FunRandomLootBoxTokenBonusPacker__isSuitable", 
    "_FunRandomLootBoxTokenBonusPacker__packLootBox", 
    "_getContentId", 
    "_getIconPath", 
    "_getToolTip", 
    "_pack", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, model, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconSize, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** File System and Packages, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMPENSATION_BONUSES_MAP", 
    "_getCompensation", 
    "_getVehicleCompensationTooltipContent"
  ], 
  "bases": [
    "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIconKey", 
    "getLabel", 
    "getRewards", 
    "getRewardsType", 
    "getShowRewardsNames", 
    "setIconKey", 
    "setLabel", 
    "setRewards", 
    "setShowRewardsNames"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getShowRewardsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setShowRewardsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconPath"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconSize, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache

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

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money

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

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_SPECIAL_ALIAS", 
    "_getContentId", 
    "_getVehicleCompensationTooltipContent", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle, tooltipData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.impl.lobby.common.lootboxes.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### fun_random.gui.impl.lobby.common.lootboxes.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.packLootboxRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.lootboxes.packLootboxes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.parseBonusesWithProbabilities

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.sortTokenFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.lootboxes.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker - **INHERITS** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setShowRewardsNames (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getShowRewardsNames (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewardsType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconSmall (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconBig (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconSmall (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconBig (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._packToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.Currency - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyExternalName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyInternalName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Currency.convertExternal (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.gold (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getShortage (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.apply (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.eventCoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.equipCoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.iterallitems (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getNegative (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toMoneyTuple (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.hasMoney (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.get (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.bpcoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.replaceAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.iteritems (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.copy (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.crystal (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getPositive (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toAbs (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getCurrency (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.isDefined (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.makeFromMoneyTuple (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.makeMoney (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.isCompound (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.extractMoneyDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money._Money__convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.isSet (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.currencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.exchange (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.makeFrom (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.isCurrencyDefined (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money._copy (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toNonNegative (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toDictsList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toSignDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getSetCurrencies (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.Money.credits (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.items (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.toDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.Money.getSignValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData._make (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialArgs (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData._asdict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData._replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isWulfTooltip (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialAlias (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.lootboxes.TooltipData.tooltip (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getWrappedEpicBonusList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker - **INHERITS** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)