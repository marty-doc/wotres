# gui.battle_pass.battle_pass_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:23

## Objects

### gui.battle_pass.battle_pass_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 118, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AttachmentsPreviewFeature", 
    "AttachmentsSetTokenBonus", 
    "BUY_ANIMATIONS_WAS_SHOWN", 
    "BattlePassConsts", 
    "BattlePassMediaPatterns", 
    "BattlePassStorageKeys", 
    "BattlePassTankmenSource", 
    "ChapterType", 
    "Currency", 
    "EXTRA_CHAPTERS_VIDEO_SHOWN", 
    "Enum", 
    "FinalReward", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HOLIDAY_SEASON_OFFSET", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IItemsCache", 
    "INDICES", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN", 
    "IS_BATTLE_PASS_START_ANIMATION_SEEN", 
    "IS_BATTLE_PASS_START_NOTIFICATION_SEEN", 
    "ItemPackEntry", 
    "ItemPackType", 
    "LAST_BATTLE_PASS_CYCLES_SEEN", 
    "LAST_BATTLE_PASS_POINTS_SEEN", 
    "PriceModel", 
    "PriceModelBuilder", 
    "QUEUE_TYPE", 
    "R", 
    "TANKMAN_BONUS_NAME", 
    "TabID", 
    "TokenPositions", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclesBonus", 
    "_BATTLE_PASS_PRICE_CURRENCY_PRIORITY", 
    "_CUSTOMIZATION_BONUS_NAME", 
    "_logger", 
    "_updateClientSettings", 
    "_updateServerSettings", 
    "absolute_import", 
    "asBPVideoName", 
    "copy", 
    "dependency", 
    "extractCompensationMoney", 
    "fillBattlePassCompoundPrice", 
    "findFirst", 
    "first", 
    "g_prbLoader", 
    "getAllFinalRewards", 
    "getAttachmentsSetInfoForChapter", 
    "getAttachmentsSetTokenForChapter", 
    "getBattlePassSetting", 
    "getBattlePassUrl", 
    "getChapterForTankmenScreen", 
    "getChapterType", 
    "getCompoundPriceDefaultID", 
    "getDataByTankman", 
    "getExtraInfoPageURL", 
    "getExtraVideoURL", 
    "getFinalTankmen", 
    "getFormattedTimeLeft", 
    "getInfoPageURL", 
    "getIntroSlidesNames", 
    "getIntroVideoURL", 
    "getMainChaptersNumbers", 
    "getNationGroups", 
    "getOfferTokenByGift", 
    "getPointsInfoStringID", 
    "getReceivedTankmenCount", 
    "getRecruitInfo", 
    "getRecruitNation", 
    "getRewardSourceByType", 
    "getStyleForChapter", 
    "getStyleInfoForChapter", 
    "getSupportedArenaBonusTypeFor", 
    "getSupportedCurrentArenaBonusType", 
    "getTankmanFirstNationGroup", 
    "getTankmanInfo", 
    "getTankmenShopPackages", 
    "getTimeExpirations", 
    "getVehicleInfoForChapter", 
    "isBattlePassActiveSeason", 
    "isExtraIntroVideoEnabled", 
    "isIntroEnabled", 
    "isIntroVideoEnabled", 
    "isPostProgressionChapter", 
    "isSeasonEndingSoon", 
    "itertools", 
    "logging", 
    "makeChapterMediaName", 
    "makeProgressionStyleMediaName", 
    "namedtuple", 
    "nations", 
    "parseAttachmentsSetToken", 
    "replace_none_kwargs", 
    "showAttachmentsSetPreview", 
    "showBPFullscreenVideo", 
    "showBattlePassStyleProgressionPreview", 
    "showFinalRewardPreviewBattlePassState", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "time_formatters", 
    "time_utils", 
    "typing", 
    "updateBattlePassSettings", 
    "updateBuyAnimationFlag", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.battle_pass.battle_pass_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.battle_pass.battle_pass_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.battle_pass.battle_pass_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.BUY_ANIMATIONS_WAS_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

buyAnimationsWasShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.BattlePassConsts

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CHAPTER", 
    "LEVEL", 
    "MEDIA", 
    "PART", 
    "STYLE", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.BattlePassStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DAILY_QUESTS_INTRO_SHOWN", 
    "FLAGS_VERSION", 
    "FLAGS_VERSION_HOLIDAY", 
    "INTRO_SHOWN", 
    "INTRO_VIDEO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ChapterType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
    "POST_PROGRESSION", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ChapterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ChapterType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_pass.battle_pass_helpers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.EXTRA_CHAPTERS_VIDEO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extraChaptersVideoShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.FinalReward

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.FinalReward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.FinalReward"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.HOLIDAY_SEASON_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController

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

### gui.battle_pass.battle_pass_helpers.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers.IItemsCache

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

### gui.battle_pass.battle_pass_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_COLLECTION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isCollectionSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isBattlePassExtraStarted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_START_ANIMATION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isBattlePassStartAnimationSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_START_NOTIFICATION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isBattlePassStarted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_pass.battle_pass_helpers.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.LAST_BATTLE_PASS_CYCLES_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBattlePassCyclesSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.LAST_BATTLE_PASS_POINTS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBattlePassPointsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getDefPrice", 
    "getDefPriceType", 
    "getDiscount", 
    "getDiscountType", 
    "getPrice", 
    "getPriceID", 
    "getPriceType", 
    "setDefPrice", 
    "setDiscount", 
    "setPrice", 
    "setPriceID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getDefPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getDefPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getDiscountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getPriceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.setDefPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.setDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModel.setPriceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.clearPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModelByItemPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.getPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_pass.battle_pass_helpers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.TANKMAN_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tmanToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.TabID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TabID._member_type_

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
  "owner_class": "gui.battle_pass.battle_pass_helpers.TabID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_helpers.TokenPositions

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TokenPositions(free, paid)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "free", 
    "paid"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TokenPositions._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TokenPositions._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TokenPositions object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TokenPositions._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TokenPositions object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TokenPositions.free

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.TokenPositions.paid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_helpers.VehiclesBonus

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers._CUSTOMIZATION_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customizations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_helpers._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.battle_pass_helpers._updateClientSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers._updateServerSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.asBPVideoName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getAllFinalRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.getBattlePassSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getBattlePassUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlPathName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getChapterForTankmenScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_helpers.getChapterType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getCompoundPriceDefaultID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compoundPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getDataByTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.getExtraVideoURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_helpers.getFinalTankmen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getInfoPageURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getIntroSlidesNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getIntroVideoURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getMainChaptersNumbers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_helpers.getPointsInfoStringID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameMode=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getRecruitNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getRewardSourceByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.getStyleForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getSupportedArenaBonusTypeFor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, isInUnit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getSupportedCurrentArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getTankmanFirstNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.getTankmanInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_helpers.getTankmenShopPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_helpers.getTimeExpirations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.getVehicleInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.isBattlePassActiveSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.isExtraIntroVideoEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.isIntroEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.isIntroVideoEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.isSeasonEndingSoon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.makeProgressionStyleMediaName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID, styleLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.parseAttachmentsSetToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.showAttachmentsSetPreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_helpers.showBPFullscreenVideo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_helpers.showBattlePassStyleProgressionPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, descr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.battle_pass.battle_pass_helpers.showFinalRewardPreviewBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.battle_pass.battle_pass_helpers.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_helpers.updateBattlePassSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_pass.battle_pass_helpers.updateBuyAnimationFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.battle_pass_helpers.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.Enum - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.Enum._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Enum - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.Enum._convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ChapterType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ChapterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ChapterType - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ChapterType._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getDefPriceType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.setPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.setDefPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.setPriceID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getDiscount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getDefPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getDiscountType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getPriceType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.getPriceID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModel.setDiscount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TabID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.TabID - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.TabID._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.FinalReward - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.FinalReward - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.FinalReward - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.FinalReward._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.TokenPositions._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.TokenPositions.paid (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.TokenPositions._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.TokenPositions._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.TokenPositions.free (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.description (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.extra (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.id (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.count (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.title (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.compensation (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.type (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.ItemPackEntry.groupID (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers.BattlePassStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers.BattlePassTankmenSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)