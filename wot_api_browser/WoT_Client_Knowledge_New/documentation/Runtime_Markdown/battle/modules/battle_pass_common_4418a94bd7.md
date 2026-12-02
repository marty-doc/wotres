# battle_pass_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_pass_common
- **Objects:** 155
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_pass_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_pass_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_PASS_CATEGORY_PATH", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKENS", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BATTLE_PASS_COST_CURRENCIES", 
    "BATTLE_PASS_ENTITLEMENT_PASS", 
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_PDATA_KEY", 
    "BATTLE_PASS_Q_CHAIN_BONUS_NAME", 
    "BATTLE_PASS_Q_CHAIN_TOKEN_PREFIX", 
    "BATTLE_PASS_RANDOM_QUEST_BONUS_NAME", 
    "BATTLE_PASS_RANDOM_QUEST_ID_PREFIX", 
    "BATTLE_PASS_RANDOM_QUEST_TOKEN_PREFIX", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_SHOP_ENTITLEMENT_PASS", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BATTLE_PASS_TICKETS_EVENT", 
    "BATTLE_PASS_TOKEN_3D_STYLE", 
    "BATTLE_PASS_TOKEN_BATTLE_BOOSTER_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BATTLE_BOOSTER_OFFER", 
    "BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BLUEPRINT_OFFER", 
    "BATTLE_PASS_TOKEN_BROCHURE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BROCHURE_OFFER", 
    "BATTLE_PASS_TOKEN_CREW_BOOK_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_CREW_BOOK_OFFER", 
    "BATTLE_PASS_TOKEN_GUIDE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_GUIDE_OFFER", 
    "BATTLE_PASS_TOKEN_LIFETIME", 
    "BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_OFFER", 
    "BATTLE_PASS_TOKEN_NEW_DEVICE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_NEW_DEVICE_OFFER", 
    "BATTLE_PASS_TOKEN_PASS", 
    "BATTLE_PASS_TOKEN_PREFIX", 
    "BATTLE_PASS_TOKEN_TROPHY_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_TROPHY_OFFER", 
    "BONUS_MERGERS", 
    "BP_TANKMEN_ENTITLEMENT_TAG_PREFIX", 
    "BattlePassConfig", 
    "BattlePassConsts", 
    "BattlePassRewardReason", 
    "BattlePassState", 
    "BattlePassStatsCommon", 
    "BattlePassTankmenSource", 
    "CurrencyBP", 
    "Enum", 
    "FinalReward", 
    "HOLIDAY_SEASON_OFFSET", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "MASK_TO_REWARD", 
    "MAX_NON_CHAPTER_POINTS", 
    "MAX_POST_PROGRESSION_LEVEL", 
    "MAX_POST_PROGRESSION_POINTS", 
    "MAX_VEHICLE_LEVEL", 
    "NON_CHAPTER_ID", 
    "NON_VEH_CD", 
    "OFFER_TOKEN_PREFIX", 
    "STARTER_PACK_LOGGING_PARTNER_ID", 
    "absolute_import", 
    "bisect", 
    "get3DStyleProgressToken", 
    "getBattlePassByGameMode", 
    "getBattlePassPassEntitlementName", 
    "getBattlePassPassTokenName", 
    "getBattlePassShopEntitlementName", 
    "getLevel", 
    "getMaxAvalable3DStyleProgressInChapter", 
    "getPostProgressionChapterID", 
    "getPostProgressionLevel", 
    "getPostProgressionLevelInCycleForRewards", 
    "getPresentLevel", 
    "getSeasonAndChapterFromBattlePassToken", 
    "getVehicleLevel", 
    "isBattlePassPassToken", 
    "isPostProgressionChapter", 
    "mergeRewards", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "struct", 
    "time", 
    "typing", 
    "unique", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_CATEGORY_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/battlepass/battlepass/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

free:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

paid:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### battle_pass_common.BATTLE_PASS_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BATTLE_PASS_ENTITLEMENT_PASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass_pass_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_Q_CHAIN_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassQuestChainToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_Q_CHAIN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:q_chain:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

randomQuestToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_ID_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass_random

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:random_quest:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### battle_pass_common.BATTLE_PASS_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_SHOP_ENTITLEMENT_PASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass_shop_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

styleProgressToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_pass_common.BATTLE_PASS_TICKETS_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_pass_common.BATTLE_PASS_TOKEN_3D_STYLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:3D_style:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_pass_common.BATTLE_PASS_TOKEN_BATTLE_BOOSTER_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:battle_booster_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_BATTLE_BOOSTER_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:battle_booster:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:blueprint_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_BLUEPRINT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:blueprint:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_BROCHURE_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:brochure_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_BROCHURE_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:brochure:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_CREW_BOOK_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:crewbook_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_CREW_BOOK_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:crewbook:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_GUIDE_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:guide_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_GUIDE_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:guide:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_LIFETIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4320

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:modernized_device_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:modernized_device:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_NEW_DEVICE_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:new_device_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_NEW_DEVICE_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:new_device:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_PASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BATTLE_PASS_TOKEN_TROPHY_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:trophy_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BATTLE_PASS_TOKEN_TROPHY_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:trophy:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.BP_TANKMEN_ENTITLEMENT_TAG_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankmen_bp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_pass_common.BattlePassConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "REWARD_IDX", 
    "TAGS_IDX", 
    "bonusPointsList", 
    "capBonus", 
    "capBonusForVehTypeCompDescr", 
    "capBonusList", 
    "chapters", 
    "currentCollectionId", 
    "finalOfferTime", 
    "getAllRegularChaptersStarterPack", 
    "getAvailableStyles", 
    "getBattlePassCost", 
    "getChapter", 
    "getChapterBorders", 
    "getChapterExpireTimestamp", 
    "getChapterIDs", 
    "getChapterLevels", 
    "getChapterRewards", 
    "getChapterStarterPack", 
    "getChapterStyleID", 
    "getExtraChapterIds", 
    "getFreeReward", 
    "getMainChapterIds", 
    "getMaxChapterLevel", 
    "getMaxChapterPoints", 
    "getPaidReward", 
    "getRegularChapterIds", 
    "getRewardByMask", 
    "getRewardByType", 
    "getRewardTypes", 
    "getSeasonRewards", 
    "getSpecialVehicles", 
    "getSpecialVehiclesByGameMode", 
    "getTags", 
    "getTankmenScreens", 
    "isActive", 
    "isBuyingAllowed", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionPresent", 
    "isRegularChapter", 
    "isSeasonTimeOver", 
    "isSpecialVehicle", 
    "iterRewardRanges", 
    "mode", 
    "points", 
    "postProgressionChapterID", 
    "postProgressionCycleLength", 
    "seasonFinish", 
    "seasonID", 
    "seasonNum", 
    "seasonStart", 
    "vehCDCaps", 
    "vehLevelCaps", 
    "vehicleCapacity", 
    "vehicleContribution"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.bonusPointsList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.capBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.capBonusForVehTypeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.capBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.chapters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.currentCollectionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.finalOfferTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_pass_common.BattlePassConfig.getAllRegularChaptersStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getAvailableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterExpireTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getChapterStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getExtraChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### battle_pass_common.BattlePassConfig.getFreeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getMainChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getMaxChapterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getMaxChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getPaidReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getRegularChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getRewardByMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getRewardByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getSeasonRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConfig.getSpecialVehiclesByGameMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConfig.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConfig.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isBuyingAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isHoliday

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isPostProgressionPresent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.isRegularChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isSeasonTimeOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConfig.iterRewardRanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (prevLvl, newLvl, rewardMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.points

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.postProgressionChapterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.postProgressionCycleLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### battle_pass_common.BattlePassConfig.seasonFinish

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.seasonID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.seasonNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.seasonStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.vehCDCaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.vehLevelCaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_pass_common.BattlePassConfig.vehicleCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConfig.vehicleContribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### battle_pass_common.BattlePassConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassRewardReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.BattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "COMPLETED", 
    "PAUSED", 
    "POST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "OtherStats", 
    "SeasonStats", 
    "_CNT_SEASONS_FORMAT", 
    "_OTHER_STATS_FORMAT", 
    "_SEASON_ID_FORMAT", 
    "_packList", 
    "_unpackList", 
    "getEmptyPackedSeasonStats", 
    "initialChapterData", 
    "initialSeasonStatsData", 
    "makeSeasonStats", 
    "packSeasonStats", 
    "packSeasonStatsWithPrevStats", 
    "unpackAllSeasonStats", 
    "unpackSeasonStats"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.OtherStats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

OtherStats(battles, maxBase, maxPost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.SeasonStats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

SeasonStats(seasonID, vehCDs, vehPoints, reachedCaps, otherStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon._packList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (inputList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon._unpackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packed, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.getEmptyPackedSeasonStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.initialChapterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.initialSeasonStatsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.makeSeasonStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (seasonID, vehiclePoints, seasonStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.packSeasonStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (seasonStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.packSeasonStatsWithPrevStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (prevPackedStats, seasonStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.unpackAllSeasonStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassStatsCommon.unpackSeasonStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.BattlePassStatsCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.BattlePassTankmenSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_pass_common.CurrencyBP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.CurrencyBP"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.Enum"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.Enum"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.FinalReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "BATTLE_QUEST", 
    "PROGRESSIVE_STYLE", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.FinalReward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_common.FinalReward"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.HOLIDAY_SEASON_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_pass_common.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.MAX_NON_CHAPTER_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.MAX_POST_PROGRESSION_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.MAX_POST_PROGRESSION_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_pass_common.NON_CHAPTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.NON_VEH_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.STARTER_PACK_LOGGING_PARTNER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

19

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_pass_common.get3DStyleProgressToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID, chapter, progressLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_pass_common.getBattlePassByGameMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battle_pass_common.getBattlePassPassEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.getBattlePassPassTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season, chapter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.getBattlePassShopEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_pass_common.getLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.getMaxAvalable3DStyleProgressInChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID, chapter, tokensIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_pass_common.getPostProgressionChapterID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.getPostProgressionLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.getPostProgressionLevelInCycleForRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cycleLength, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### battle_pass_common.getPresentLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.getSeasonAndChapterFromBattlePassToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.getVehicleLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_pass_common.isBattlePassPassToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.mergeRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage, rewardsToMerge)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_pass_common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_pass_common.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_pass_common.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_pass_common.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassRewardReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_pass_common.CurrencyBP - **DECLARES_METHOD** -> battle_pass_common.CurrencyBP._member_type_ (Runtime class dictionary)
- battle_pass_common - **IMPORTS** -> struct (Runtime module namespace reference)
- battle_pass_common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.Enum - **DECLARES_METHOD** -> battle_pass_common.Enum._member_type_ (Runtime class dictionary)
- battle_pass_common.Enum - **DECLARES_METHOD** -> battle_pass_common.Enum._convert (Runtime class dictionary)
- battle_pass_common - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_pass_common.BattlePassConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.chapters (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.capBonus (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.capBonusList (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getFreeReward (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isDisabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.seasonNum (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.seasonFinish (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.seasonID (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.seasonStart (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.isHoliday (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getRewardByType (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isActive (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getTags (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getPaidReward (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.points (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_PROPERTY** -> battle_pass_common.BattlePassConfig.mode (Runtime property descriptor)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isPaused (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.isEnabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig - **DECLARES_METHOD** -> battle_pass_common.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- battle_pass_common.FinalReward - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- battle_pass_common.FinalReward - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_pass_common.FinalReward - **DECLARES_METHOD** -> battle_pass_common.FinalReward._member_type_ (Runtime class dictionary)
- battle_pass_common - **IMPORTS** -> bisect (Runtime module namespace reference)
- battle_pass_common.BattlePassState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_pass_common.BattlePassTankmenSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common - **IMPORTS** -> time (Runtime module namespace reference)
- battle_pass_common.BattlePassStatsCommon - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.OtherStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon._unpackList (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.packSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.unpackSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.initialSeasonStatsData (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.makeSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.initialChapterData (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.SeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon._packList (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.getEmptyPackedSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.packSeasonStatsWithPrevStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon - **DECLARES_METHOD** -> battle_pass_common.BattlePassStatsCommon.unpackAllSeasonStats (Runtime class dictionary)