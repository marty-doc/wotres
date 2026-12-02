# holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer
- **Objects:** 350
- **Updated:** 2026-12-02 11:19:19

## Objects

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 141, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BLUEPRINT_NATION_ORDER", 
    "BaseBonusUIPacker", 
    "BattlePassCustomizationsBonusPacker", 
    "BonusModel", 
    "BonusUIPacker", 
    "BundleRewardItemModel", 
    "CREEBOOK_NATION_ORDER", 
    "CREW_BOOK_TYPES", 
    "CelebrityQuestTokenParts", 
    "CollapseInscriptionBonusPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "DossierBonusUIPacker", 
    "EPIC_AWARD_SIZE", 
    "EntitlementBonusUIPacker", 
    "ExtendedBlueprintBonusUIPacker", 
    "GUEST_ECONOMIC_BONUS_ID", 
    "GUI_ITEM_TYPE", 
    "GuestRewardItemModel", 
    "GuestsQuestsTokens", 
    "HOATMReward", 
    "HOBaseBonusUIPacker", 
    "HOCelebrityTokenBonusUIPacker", 
    "HOChallengeTmanTemplateBonusPacker", 
    "HOCurrenciesBonusUIPacker", 
    "HOCustomization3Dand2DbonusUIPacker", 
    "HODossierBonusUIPacker", 
    "HOPetsBonusUIPacker", 
    "HOPiggyBankCustomizationBonusUIPacker", 
    "HOPremVehiclesBonusUIPacker", 
    "HORandomResourceBonusUIPacker", 
    "HOTmanTemplateBonusPacker", 
    "HOTokenBonusUIPacker", 
    "HOToyBonusUIPacker", 
    "HOToyBonusUIPackerExtra", 
    "HOVehicleCompensationBonusUIPacker", 
    "HOVehiclesBonusUIPacker", 
    "HO_TOOLTIPS", 
    "HoToyIconBonusModel", 
    "HolidayOps", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "IconBonusModel", 
    "LARGE_AWARD_SIZE", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MEDIUM_AWARD_SIZE", 
    "ProgressRewardItemModel", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RewardItemModel", 
    "RewardsModel", 
    "SackLootBox", 
    "SackRewardModel", 
    "SimpleBonus", 
    "SimpleBonusUIPacker", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokenType", 
    "TooltipData", 
    "VEHICLE_RENT_ICON_POSTFIX", 
    "VEH_COMP_R_ID", 
    "VehicleBonusModel", 
    "VehicleCompensationModel", 
    "VehiclesBonusUIPacker", 
    "_CHALLENGE_BONUSES_ORDER", 
    "_GUEST_BONUSES_ORDER", 
    "_HOCelebrityCustomizationBonusUIPacker", 
    "_HOChallengeCustomizationBonusUIPacker", 
    "_HOCustomizationBonusUIPacker", 
    "_HOCustomizationCollapsedBonusUIPacker", 
    "_HOLevelUpCustomizationBonusUIPacker", 
    "_HOSackCustomizationBonusUIPacker", 
    "_HOSackRandomBonusUIPacker", 
    "_HOSackRewardCustomizationBonusUIPacker", 
    "_HO_LEVELUP_BONUSES_ORDER", 
    "_logger", 
    "_prepareBonuses", 
    "absolute_import", 
    "backport", 
    "challengeQuestBonusSortOrder", 
    "createDiscountBonusModel", 
    "createTooltipData", 
    "defaultdict", 
    "dependency", 
    "first", 
    "formatEliteVehicle", 
    "formatedBonusSortOrder", 
    "getAdvancedBonusName", 
    "getChallengeBonusPacker", 
    "getCoinToken", 
    "getDefaultBonusPackersMap", 
    "getHOBonusPacker", 
    "getHOCelebityGuestAwardsBonusPacker", 
    "getHOCelebrityGuestRewardBonuses", 
    "getHOCoins", 
    "getHOLevelUpBonusSortOrder", 
    "getHOMarketplaceAwardsBonusPacker", 
    "getHOMarketplaceAwardsCollapsedBonusPacker", 
    "getHOMarketplaceRewardBonuses", 
    "getHORandomsBonusPacker", 
    "getHOSackBonusPacker", 
    "getHolidayOpsSetting", 
    "getIconResourceName", 
    "getLevelUpBonusPacker", 
    "getLevelUpHugeBonusPacker", 
    "getLocalizedBonusName", 
    "getMasteryProgressionBonusPacker", 
    "getNYSackRewardBonusPacker", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getPiggyBankBonusPacker", 
    "getRecruitInfo", 
    "guestQuestBonusSortOrder", 
    "int2roman", 
    "isBonusInOrder", 
    "listvalues", 
    "logging", 
    "lzip", 
    "makeTooltip", 
    "packBonusModelAndTooltipData", 
    "parseComplexToken", 
    "str", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createBonusModel", 
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_getUserName", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._createBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customizationItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customizationItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIntCD", 
    "setIntCD"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EPIC_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

s360x270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUEST_ECONOMIC_BONUS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nyGuestEconomic

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward.ShortName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isBigImageUsed", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getAchievementLabel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker._getAchievementLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createUINameWithPrem"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker._createUINameWithPrem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOTmanTemplateBonusPacker__getBonusImageName", 
    "_HOTmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_injectAwardID", 
    "_isBigImageUsed", 
    "_pack"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._injectAwardID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getImageSize"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra._getImageSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_HOVehiclesBonusUIPacker__fillVehicle", 
    "_createUINameWithPrem", 
    "_getContentId", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__convertCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle, tooltipData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__fillVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._createUINameWithPrem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.MEDIUM_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

medium

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.R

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsReceived", 
    "setIsReceived"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.getIsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.setIsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackLootBox

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "LEVEL_1", 
    "LEVEL_2", 
    "LEVEL_3", 
    "LEVEL_4", 
    "LEVEL_5", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.carouselFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TOOLTIPS_CONSTANTS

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VEHICLE_RENT_ICON_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_rent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VEH_COMP_R_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61990

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "compensatedItem", 
    "getCompensatedItemType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.vehicle_bonus_model.VehicleBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.compensatedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.getCompensatedItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOChallengeCustomizationBonusUIPacker__preformat", 
    "_createBonusModel", 
    "_getBonusModel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._HOChallengeCustomizationBonusUIPacker__preformat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._createBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOCustomizationCollapsedBonusUIPacker__preformat", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._HOCustomizationCollapsedBonusUIPacker__preformat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._createBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._createBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._logger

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.challengeQuestBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.createDiscountBonusModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.formatedBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, bonusOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getChallengeBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getCoinToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOCelebrityGuestRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOCoins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOLevelUpBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOMarketplaceRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHORandomsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOSackBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getLevelUpBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getMasteryProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getNYSackRewardBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getPiggyBankBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.guestQuestBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackLootBox - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra._getImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.getIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.setIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_pass.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.getCompensatedItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.compensatedItem (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.level (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.context (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__fillVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._createUINameWithPrem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._HOChallengeCustomizationBonusUIPacker__preformat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker._createUINameWithPrem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward.ShortName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rpartition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.endswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.splitlines (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.find (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.index (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isprintable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.format_map (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rsplit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.decode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.encode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.translate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.startswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.join (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.partition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rfind (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.maketrans (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isidentifier (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._HOCustomizationCollapsedBonusUIPacker__preformat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict.copy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.updateContext (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getCompensationReason (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getContext (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.carouselFormat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isEqual (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._injectAwardID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker._getAchievementLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIsCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getProbability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setProbability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIsCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setIsElite (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getIsElite (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getBigImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getToyID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setIsNew (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setToyID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getIsNew (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker.packCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__getTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._hasUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOChallengeMission (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOCelebrityActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packUnlockBonusToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOSackOwnerUnlockToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packEmptyToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOEconomicToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOMarketplaceUnlockToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.bonuses.discount_bonus_model.DiscountBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._EntitlementBonusUIPacker__packCommonEntitlement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__getTooltipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._hasUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packVariadicDiscounts (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packMasteryDiscountToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._packTokenWithUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._CollapseInscriptionBonusPacker__needCollapse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialArgs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isSpecial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isWulfTooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialAlias (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.tooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setHasNewActivity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getHasNewActivity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getOverlayType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setOverlayType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HO_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)