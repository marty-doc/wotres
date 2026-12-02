# gui.impl.lobby.winback.winback_bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.winback.winback_bonuses
- **Objects:** 350
- **Updated:** 2026-12-02 11:14:12

## Objects

### gui.impl.lobby.winback.winback_bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/winback_bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BlueprintBonusTypes", 
    "GoodiesBonus", 
    "IGoodiesCache", 
    "IWinbackController", 
    "Money", 
    "ONE_DAY", 
    "OrderedDict", 
    "RentType", 
    "RewardName", 
    "SimpleBonus", 
    "TOOLTIPS_CONSTANTS", 
    "Vehicle", 
    "WinbackSelectableBonus", 
    "WinbackSelectableRewardManager", 
    "WinbackVehicleBonus", 
    "WinbackVehicleDiscountBonus", 
    "backport", 
    "dependency", 
    "first", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getNonCompensationToken", 
    "getPriceWithDiscount", 
    "getServerUTCTime", 
    "getUnlockPrice", 
    "getWinbackRewardsTimeLeft"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.RewardName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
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

### gui.impl.lobby.winback.winback_bonuses.RewardName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.RewardName"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus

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

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_bonuses.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.winback.winback_bonuses.Vehicle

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

### gui.impl.lobby.winback.winback_bonuses.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.impl.lobby.winback.winback_bonuses.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.winback.winback_bonuses.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.winback.winback_bonuses.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getFirstGift", 
    "getLevel", 
    "getPurchaseDiscount", 
    "getResearchDiscount", 
    "getToken", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getFirstGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getPurchaseDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getResearchDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_winbackController", 
    "getBonusOffer", 
    "getFirstOfferGift", 
    "getRawBonusOptions", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager._MULTIPLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getFirstOfferGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getRawBonusOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonuses.getDiscountFromBlueprint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.getPriceWithDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, resourceData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.getUnlockPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonuses.getWinbackRewardsTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager._MULTIPLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getFirstOfferGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getRawBonusOptions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonuses.RewardName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.RewardName - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.RewardName._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.updateContext (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getDescription (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus._format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.setValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getContext (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isEqual (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.RentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.RentType - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.RentType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.gold (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.replace (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.apply (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.get (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money._copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.Money.credits (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getRentTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getCrewLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.isRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getUnlockModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getVehData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicleCDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **INHERITS** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getXPs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getBlueprintCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getResources (Runtime class dictionary)