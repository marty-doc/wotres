# gui.game_control.battle_pass_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.game_control.battle_pass_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:13

## Objects

### gui.game_control.battle_pass_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/battle_pass_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_PDATA_KEY", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BP_TANKMEN_ENTITLEMENT_TAG_PREFIX", 
    "BattlePassActivateChapterProcessor", 
    "BattlePassAwardsManager", 
    "BattlePassConfig", 
    "BattlePassConsts", 
    "BattlePassController", 
    "BattlePassRewardLogic", 
    "BattlePassState", 
    "BattlePassStateMachine", 
    "BattleRoyaleTopPoints", 
    "ChapterState", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IBattlePassController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "NON_CHAPTER_ID", 
    "NON_VEH_CD", 
    "OFFERS_ENABLED_KEY", 
    "PointsDifference", 
    "QUEUE_TYPE", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleNotifier", 
    "TankmenEntitlementsCache", 
    "TopPoints", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "awardsFactory", 
    "bisect", 
    "deepcopy", 
    "dependency", 
    "division", 
    "findFirst", 
    "first", 
    "g_playerEvents", 
    "getBattlePassPassTokenName", 
    "getMaxAvalable3DStyleProgressInChapter", 
    "getOfferTokenByGift", 
    "getPointsInfoStringID", 
    "getRecruitInfo", 
    "getTankmanFirstNationGroup", 
    "groupby", 
    "isPostProgressionChapter", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "namedtuple", 
    "range", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "zip"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ARENA_BONUS_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BATTLE_PASS_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.BATTLE_PASS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BATTLE_PASS_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BP_TANKMEN_ENTITLEMENT_TAG_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankmen_bp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassActivateChapterProcessor__WAITING_TEXT", 
    "_BattlePassActivateChapterProcessor__battlePassController", 
    "_BattlePassActivateChapterProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.bonusPointsList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonusForVehTypeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.chapters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.currentCollectionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.finalOfferTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getAllRegularChaptersStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getAvailableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterExpireTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig.getExtraChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.BattlePassConfig.getFreeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getMainChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getPaidReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getRegularChapterIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getSeasonRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehiclesByGameMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isBuyingAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig.isHoliday

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isPostProgressionPresent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.isRegularChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isSeasonTimeOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.iterRewardRanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (prevLvl, newLvl, rewardMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassConfig.points

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionChapterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionCycleLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonFinish

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.vehCDCaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.vehLevelCaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.vehicleCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConfig.vehicleContribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.BattlePassConsts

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassRewardLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_BattlePassRewardLogic__battlePassController", 
    "_BattlePassRewardLogic__getChapterFromRewardsToChoose", 
    "_BattlePassRewardLogic__getValidRewardsToChoose", 
    "_BattlePassRewardLogic__itemsCache", 
    "_BattlePassRewardLogic__machine", 
    "_BattlePassRewardLogic__startAfterTurningOnMachine", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "postClosePreview", 
    "postPreviewOpen", 
    "postStateEvent", 
    "postStringEvent", 
    "setChapterForStyle", 
    "start", 
    "startManualFlow", 
    "startRewardFlow", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardsToChoose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsToChoose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.extendRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getChosenStyleChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getLeftRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasActiveFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasRewardToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postClosePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postPreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStringEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.setChapterForStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.startManualFlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.startRewardFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards, data, packageRewards, starterPack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.BattlePassState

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleRoyaleTopPoints(label, points)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleRoyaleTopPoints object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleRoyaleTopPoints object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.battle_pass_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.battle_pass_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.battle_pass_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.battle_pass_controller.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.IOffersDataProvider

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.game_control.battle_pass_controller.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Entities and Components, Equipment and Consumables

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.NON_CHAPTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.NON_VEH_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.OFFERS_ENABLED_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isOffersEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.PointsDifference

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PointsDifference(bonus, top, textID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "textID", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.PointsDifference._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.PointsDifference._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PointsDifference object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.PointsDifference._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PointsDifference object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.PointsDifference.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.PointsDifference.textID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_pass_controller.PointsDifference.top

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.SimpleNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TankmenEntitlementsCache__balanceCache", 
    "_TankmenEntitlementsCache__createEntitlementFromResponse", 
    "_TankmenEntitlementsCache__createFilter", 
    "_TankmenEntitlementsCache__createFilterByTags", 
    "_TankmenEntitlementsCache__isSyncing", 
    "_TankmenEntitlementsCache__request", 
    "_TankmenEntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "update", 
    "updateWithDelay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementsFilter, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.updateWithDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filter, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.battle_pass_controller.TopPoints

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TopPoints(label, winPoint, losePoint)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "losePoint", 
    "winPoint"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TopPoints object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TopPoints object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints.losePoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.TopPoints.winPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.battle_pass_controller.awardsFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.getBattlePassPassTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season, chapter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.getMaxAvalable3DStyleProgressInChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID, chapter, tokensIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.battle_pass_controller.getPointsInfoStringID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameMode=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.getTankmanFirstNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_pass_controller.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_pass_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_pass_controller.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_pass_controller.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_pass_controller.zip"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.battle_pass_controller.PointsDifference - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.PointsDifference._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.PointsDifference.bonus (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.PointsDifference.top (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.PointsDifference.textID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.PointsDifference._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.PointsDifference - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.PointsDifference._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.isVisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.battle_pass_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.TopPoints - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TopPoints._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.TopPoints.losePoint (Runtime property descriptor)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.TopPoints.label (Runtime property descriptor)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TopPoints._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TopPoints._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.TopPoints.winPoint (Runtime property descriptor)
- gui.game_control.battle_pass_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.label (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.points (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.chapters (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.capBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.capBonusList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getFreeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.seasonNum (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.seasonFinish (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.seasonID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.seasonStart (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.isHoliday (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getTags (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getPaidReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.points (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassConfig.mode (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.zip - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.zip.next (Runtime class dictionary)
- gui.game_control.battle_pass_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.battle_pass_controller.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.battle_pass_controller.range - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.range.count (Runtime class dictionary)
- gui.game_control.battle_pass_controller.range - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.range.index (Runtime class dictionary)
- gui.game_control.battle_pass_controller.range - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.range.stop (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.range.start (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.range.step (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._successHandler (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._request (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._errorHandler (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.battle_pass_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.battle_pass_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache.updateWithDelay (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache.getBalance (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__request (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.getLeftRewardsCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStateEvent (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.getChosenStyleChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.postPreviewOpen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.startRewardFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStringEvent (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.postClosePreview (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.startManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.setChapterForStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasActiveFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.extendRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.getRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassRewardLogic.start (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ChapterState - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.ChapterState._member_type_ (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.battle_pass_controller - **IMPORTS** -> bisect (Runtime module namespace reference)
- gui.game_control.battle_pass_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.battle_pass_controller.BattlePassController - **INHERITS** -> skeletons.gui.game_control.IBattlePassController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getPackedBonusPointsList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSeasonID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToExtraChapterExpired (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__clearFields (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getStylesConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateVoicedTankmenGroupNames (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getRewardLogic (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__isBPTankmanToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onResponse (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterIndex (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__doesAnyChapterFitCriteria (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getFreePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isChapterExists (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onConfigChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getLevelProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isFinalLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTankmenTagForRequest (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isHoliday (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isVisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__checkIfRewardIsToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__validateOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSettingsStorage (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifySeasonChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.hasExtra (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToNotifySeasonChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.activateChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.onLobbyInited (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSeasonNum (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isRareLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersUpdated (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeUntilStart (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifyExtraChapterExpired (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getSingleAward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isValidBattleType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._getEvents (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersStateChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__bonusPointsDiffList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.isChapterActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.getLevelPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassController.takeAllRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.groupby - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.groupby.next (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.battle_pass_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.battle_pass_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.configure (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.getChosenStyleChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.saveRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.clearManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsData (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.choice (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.video (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.post (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.clearSelf (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.removeRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.getLeftRewardsCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasVideo (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.setChapterForStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.hasActiveFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.hasRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.extendRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.lobby (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.setManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.clearChapterStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.game_control.battle_pass_controller.BattlePassStateMachine.reward (Runtime property descriptor)
- gui.game_control.battle_pass_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.battle_pass_controller.Event - **DECLARES_METHOD** -> gui.game_control.battle_pass_controller.Event.clear (Runtime class dictionary)