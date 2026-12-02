# comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 107, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BonusTypes", 
    "BonusUIPacker", 
    "C11nProgressTokenBonus", 
    "COMP7_TOKEN_WEEKLY_REWARD_NAME", 
    "COMP7_TOOLTIPS", 
    "Comp7BonusModel", 
    "Comp7CrystalBonusPacker", 
    "Comp7CustomizationBonusUIPacker", 
    "Comp7DogTagUIPacker", 
    "Comp7DossierBonusUIPacker", 
    "Comp7OfferBonusUIPacker", 
    "Comp7SelectableRewardManager", 
    "Comp7StyleBonusModel", 
    "Comp7StyleProgressBonusUIPacker", 
    "Comp7TankmenBonusUIPacker", 
    "Comp7TokenWeeklyRewardUIPacker", 
    "Comp7VehicleBonusUIPacker", 
    "Comp7YearlyCrewBonusUIPacker", 
    "Comp7YearlyCustomizationsBonus", 
    "Comp7YearlyCustomizationsBonus2D", 
    "Comp7YearlyCustomizationsBonus3D", 
    "Comp7YearlyMetaOfferPacker", 
    "Comp7YearlySlotsBonus", 
    "Comp7YearlyStylePacker", 
    "ComponentViewType", 
    "CountableIntegralBonus", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "CustomizationsBonusHelper", 
    "DogTagComponentsUIPacker", 
    "DogTagType", 
    "DossierBonusUIPacker", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "R", 
    "SELECTABLE_BONUS_NAME", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TankmenBonus", 
    "TankmenBonusUIPacker", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BONUSES", 
    "_DOG_TAG_VIEW_TYPE_TO_DOG_TAG_TYPE_ENUM", 
    "_OFFER_REWARDS_ORDER", 
    "_QUALIFICATION_REWARDS_BONUSES_ORDER", 
    "_RANK_REWARDS_BONUSES_ORDER", 
    "_TOKENS_REWARDS_BONUSES_ORDER", 
    "_YEARLY_REWARDS_BONUSES_ORDER", 
    "_YEARLY_REWARD_META_BONUSES_ORDER", 
    "_getComp7BonusPackersMap", 
    "_getComp7YearlyBonuses", 
    "_getOfferRewardTokensSortKey", 
    "_getSortKey", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "componentConfigAdapter", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "first", 
    "getBonusType", 
    "getComp7BonusPacker", 
    "getComp7ProgressionStyleCamouflage", 
    "getComp7YearlyBonusPacker", 
    "getComp7YearlyMetaBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getFullUserName", 
    "getNationConfig", 
    "getNonQuestBonuses", 
    "getVehicleCrewReward", 
    "getWeeklyMissionsMapping", 
    "getWeeklyPBSBonusPacker", 
    "isComp7OfferYearlyRewardToken", 
    "logging", 
    "mergeBonuses", 
    "mergeOffers", 
    "offerRewardGiftToken", 
    "packQualificationRewardsQuestBonuses", 
    "packQuestBonuses", 
    "packRanksRewardsQuestBonuses", 
    "packSelectedRewardsBonuses", 
    "packTokensRewardsQuestBonuses", 
    "packYearlyRewardMetaView", 
    "packYearlyRewardVehicleBonuses", 
    "packYearlyRewardsBonuses", 
    "splitBonuses", 
    "splitDossierBonuses", 
    "tankmen", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "BADGE", 
    "BADGE_SUFFIX", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CREDITS", 
    "CREW", 
    "CREWBOOK", 
    "CRYSTAL", 
    "DELUXE_DEVICE", 
    "DOGTAG_BACKGROUND", 
    "DOGTAG_ENGRAVING", 
    "EQUIPMENT", 
    "EQUIP_COIN", 
    "NONE", 
    "OFFER", 
    "OPTIONAL_DEVICE", 
    "PREMIUM", 
    "RENT_VEHICLE", 
    "STYLE", 
    "STYLE_3D", 
    "STYLE_3D_PROGRESS", 
    "STYLE_PROGRESS", 
    "TOKEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOKEN_WEEKLY_REWARD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7TokenWeeklyReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getClaimed", 
    "getDogTagType", 
    "getGroupName", 
    "getIsPeriodic", 
    "getItem", 
    "getOverlayType", 
    "setClaimed", 
    "setDogTagType", 
    "setGroupName", 
    "setIsPeriodic", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getIsPeriodic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setIsPeriodic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ICON_NAME", 
    "_ICON_NAME_PROGRESSION", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBadgeTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_comp7Controller", 
    "_getToolTip", 
    "_itemsCache", 
    "_offersDataProvider", 
    "_pack", 
    "_selectableRewardManager"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._selectableRewardManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCountPerToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "setBranchID", 
    "setProgressLevel", 
    "setStyleID"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.comp7_bonus_model.Comp7BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getProgressLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setProgressLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7StyleProgressBonusUIPacker__c11nService", 
    "_Comp7StyleProgressBonusUIPacker__getIcon", 
    "_Comp7StyleProgressBonusUIPacker__getLabel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "_packTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (styleID, progressLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (camo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getLabel", 
    "_packTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getGiftCount"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker._getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CountableIntegralBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getBonusC11Item", 
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusC11Item

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getDogTagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getAchievementTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_TankmanInfoRecord", 
    "_makeTmanInfoByDescr", 
    "formatValue", 
    "getCount", 
    "getIcon", 
    "getTankmenData", 
    "getTankmenDataForCrew", 
    "getTankmenGroups", 
    "getTooltipIcon"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._TankmanInfoRecord

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmanInfoRecord(nationID, role, vehicleTypeID, firstNameID, fnGroupID, lastNameID, lnGroupID, iconID, iGroupID, isPremium, freeXP, skills, isFemale, freeSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._makeTmanInfoByDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, td)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenDataForCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD, roleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus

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

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getComp7BonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getComp7YearlyBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specificCustomization=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getOfferRewardTokensSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7BonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7ProgressionStyleCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7YearlyBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7YearlyMetaBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getFullUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, firstNameID, lastNameID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getNationConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getVehicleCrewReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehiclesReward)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getWeeklyPBSBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.isComp7OfferYearlyRewardToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.mergeOffers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packQualificationRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packRanksRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packSelectedRewardsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packTokensRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packYearlyRewardVehicleBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._selectableRewardManager (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker._getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType.getTabIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusC11Item (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._make (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.level (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.context (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._packDogTag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._TankmanInfoRecord (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D - **INHERITS** -> gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus - **INHERITS** -> gui.server_events.bonuses.CountableIntegralBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getClaimed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setOverlayType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getOverlayType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setDogTagType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getIsPeriodic (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setIsPeriodic (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getDogTagType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setClaimed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D - **INHERITS** -> gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.comp7_bonus_model.Comp7BonusModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._Comp7TankmenBonusUIPacker__getTankmanGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBanned (Runtime property descriptor)