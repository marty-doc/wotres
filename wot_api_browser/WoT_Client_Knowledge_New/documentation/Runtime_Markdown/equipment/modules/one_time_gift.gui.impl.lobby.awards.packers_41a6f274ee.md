# one_time_gift.gui.impl.lobby.awards.packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.awards.packers
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:12

## Objects

### one_time_gift.gui.impl.lobby.awards.packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BonusModel", 
    "BonusUIPacker", 
    "DEFAULT_COLLECTORS_COMP_ORDER", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonus", 
    "DossierBonusUIPacker", 
    "FittingItem", 
    "IOneTimeGiftController", 
    "ItemBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonus", 
    "ItemsBonusFormatter", 
    "OTG_EQUIPMENT_SET_BONUS_NAME", 
    "OTG_EQUIPMENT_SET_COUNT_VAL", 
    "OTG_FREE_BRANCH_BONUS_NAME", 
    "OTG_MISSION_TOKEN_BONUS_NAME", 
    "OTG_MISSION_TOKEN_PREFIX", 
    "OneTimeGiftDossierBonusUIPacker", 
    "OneTimeGiftExtendedVehiclesBonusUIPacker", 
    "OneTimeGiftItemBonusUIPacker", 
    "OneTimeGiftSimpleVehiclesBonusUIPacker", 
    "OneTimeGiftTokensBonusUIPacker", 
    "OptionalDevice", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokensBonus", 
    "VehicleBonusModel", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "X3CrewTokensBonus", 
    "X5BattleTokensBonus", 
    "_AdditionalCustomizationBonusUIPacker", 
    "_convertRentType", 
    "_getCollectorsCompensationOrder", 
    "_getOTGSplitBonusFunction", 
    "_logger", 
    "_splitBonuses", 
    "absolute_import", 
    "backport", 
    "composeBonuses", 
    "composeVehicleBonuses", 
    "createTooltipData", 
    "dependency", 
    "filterNonOwnedVehicles", 
    "getDefaultBonusPackersMap", 
    "getNonQuestBonuses", 
    "getOTGMixedRewardsBonusPacker", 
    "getOTGVehicleRewardsBonusPacker", 
    "getSplitBonusFunction", 
    "logging", 
    "makeTooltip", 
    "mergeBonuses", 
    "packFreeBranchBonus", 
    "removeNationFromTechName", 
    "replaceHyphenToUnderscore", 
    "splitBonuses", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.AWARDS_SIZES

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

### one_time_gift.gui.impl.lobby.awards.packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_ACHIEVEMENT_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_achievement

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_BADGE_ICON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

badge_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_BADGE_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_badge

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DossierBonus__getAchievementImages", 
    "_DossierBonus__getCommonAwardsVOs", 
    "_DossierBonus__getEpicBonusImages", 
    "_DossierBonus__getItems", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getAchievements", 
    "getAchievementsFromDossier", 
    "getBadges", 
    "getRecords"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getAchievementImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getEpicBonusImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievementsFromDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statsBlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getAchievementTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Localization and Text

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** Animation, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getItem", 
    "getOverlayType", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OTG_EQUIPMENT_SET_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

oneTimeGiftEquipmentSet

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OTG_MISSION_TOKEN_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

oneTimeGiftMission

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.OTG_MISSION_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_mission:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftItemBonusUIPacker__filterBonusItems", 
    "_OneTimeGiftItemBonusUIPacker__packEquipmentSet", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, filter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker.packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken", 
    "_OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packCommon"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.R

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

### one_time_gift.gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TOOLTIP_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "ONE_TIME_GIFT_VEHICLE_TOOLTIP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel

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

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker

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

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getNation", 
    "getTechName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIsElite", 
    "setNation", 
    "setTechName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, User Interface

### one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### one_time_gift.gui.impl.lobby.awards.packers._getCollectorsCompensationOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers._getOTGSplitBonusFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### one_time_gift.gui.impl.lobby.awards.packers._splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.filterNonOwnedVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleBonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### one_time_gift.gui.impl.lobby.awards.packers.getOTGMixedRewardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.packers.getOTGVehicleRewardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.packers.getSplitBonusFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.removeNationFromTechName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.packers.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconBySize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconResource (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._packCommon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getTokens (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TOOLTIP_CONSTANTS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIndex (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIsCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getProbability (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIndex (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setProbability (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIsCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setTechName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getTechName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getIsElite (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setIsElite (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconBySize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconResource (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayInstall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isDeluxe (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isTrophy (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.shortDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInSetup (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayRemove (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isRegular (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgraded (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isModernized (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.level (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._compare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgradable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getRecords (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievements (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.compensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getItem (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setItem (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker.packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.hasIconFormat (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.iconSmall (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getTarget (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShopIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayInstall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentPromotion (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBonusIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getExtraIconInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestore (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInSetup (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getGUIEmblemID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRented (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.inventoryCount (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._mayPurchase (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isHidden (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.sellPrices (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getSellPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestorePossible (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInOtherLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchase (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfoKey (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isForSale (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._isEnoughMoney (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRemove (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremiumIGR (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.name (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getParams (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.level (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isUnlocked (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.descriptor (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.restoreInfo (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getConflictedEquipments (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getRentPackage (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.icon (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPreviewAllowed (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremium (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userType (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentInfo (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortUserName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestoreAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullyConfigured (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRemovable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getInstalledVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longUserName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isSecret (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.minRentPrice (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.TARGETS (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInInventory (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainForMoney (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBuyPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isCollectible (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getDescriptor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentLeftTime (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._sortByType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._compare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getAltPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getMechanics (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.buyPrices (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__getSortedBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__applyPackMethodsInOrder (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)