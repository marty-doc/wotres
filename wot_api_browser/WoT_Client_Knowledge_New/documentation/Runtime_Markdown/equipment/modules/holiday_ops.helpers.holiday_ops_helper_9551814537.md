# holiday_ops.helpers.holiday_ops_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.holiday_ops_helper
- **Objects:** 180
- **Updated:** 2026-12-02 11:19:46

## Objects

### holiday_ops.helpers.holiday_ops_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ADDITIONAL_BONUS_NAME_GETTERS", 
    "AccountSettings", 
    "BLUEPRINT_NATION_ORDER", 
    "BlueprintsBonusSubtypes", 
    "CELEBRITY_MARATHON_PREFIX", 
    "CELEBRITY_QUESTS_PREFIX", 
    "CREEBOOK_NATION_ORDER", 
    "CREW_BOOK_RARITY", 
    "CREW_BOOK_TYPES", 
    "HOATMReward", 
    "HO_LEVEL_PREFIX", 
    "HolidayOps", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "IS_ROMAN_NUMBERS_ALLOWED", 
    "LOOTBOX_TOKEN_PREFIX", 
    "NewYearLootBoxes", 
    "NyDiscountRewardTooltip", 
    "R", 
    "TOTAL_KEY", 
    "_ARABIC_NUMBERS_LANGUAGE_CODES", 
    "_BONUSES_ORDER", 
    "_BONUSES_ORDER_CACHE", 
    "_NATION_ORDER", 
    "_TOKEN_TO_NAME", 
    "absolute_import", 
    "backport", 
    "backportTooltipDecorator", 
    "dependency", 
    "first", 
    "formatRomanNumber", 
    "getAdvancedBonusName", 
    "getCoinToken", 
    "getCoinType", 
    "getHOGeneralConfig", 
    "getHOSackOwnerConfig", 
    "getHolidayOpsSetting", 
    "getLanguageCode", 
    "getMasteryChallengeRewardConfig", 
    "getRewardKitsCount", 
    "hoCreateToolTipContentDecorator", 
    "int2roman", 
    "nyBonusSortOrder", 
    "parseGuestToken", 
    "parseHOChallengeToken", 
    "parseHOLevelToken", 
    "setHolidayOpsSetting", 
    "str", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops.helpers.holiday_ops_helper.AccountSettings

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.BlueprintsBonusSubtypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.holiday_ops_helper.CELEBRITY_MARATHON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_mrthn_clbty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.holiday_ops_helper.CELEBRITY_QUESTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_clbty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.helpers.holiday_ops_helper.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.holiday_ops_helper.HOATMReward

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

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.HOATMReward.ShortName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.HOATMReward"
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.HO_LEVEL_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:level

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.holiday_ops_helper.HolidayOps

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

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController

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

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.holiday_ops_helper.IItemsCache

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

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

### holiday_ops.helpers.holiday_ops_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.holiday_ops_helper.IS_ROMAN_NUMBERS_ALLOWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### holiday_ops.helpers.holiday_ops_helper.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.holiday_ops_helper.NewYearLootBoxes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, variadicID, discount, isCurrentProgressionCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip"
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.TOTAL_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

total

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.holiday_ops_helper.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### holiday_ops.helpers.holiday_ops_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.formatRomanNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.getAdvancedBonusName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.getCoinToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.getCoinType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.getHOSackOwnerConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.holiday_ops_helper.getMasteryChallengeRewardConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops.helpers.holiday_ops_helper.getRewardKitsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.holiday_ops_helper.hoCreateToolTipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### holiday_ops.helpers.holiday_ops_helper.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.nyBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preformattedBonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.parseGuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.parseHOChallengeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.parseHOLevelToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.holiday_ops_helper.str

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

### holiday_ops.helpers.holiday_ops_helper.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.holiday_ops_helper.str"
}

### holiday_ops.helpers.holiday_ops_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip._initialize (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.NyDiscountRewardTooltip.viewModel (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.helpers.holiday_ops_helper.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.holiday_ops_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.holiday_ops_helper.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.NewYearLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.HOATMReward - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.HOATMReward - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.HOATMReward.ShortName (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.rpartition (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.endswith (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.splitlines (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.find (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.index (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.isprintable (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.format_map (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.rsplit (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.decode (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.split (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.encode (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.translate (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.startswith (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.replace (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.join (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.partition (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.rfind (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.maketrans (Runtime class dictionary)
- holiday_ops.helpers.holiday_ops_helper.str - **DECLARES_METHOD** -> holiday_ops.helpers.holiday_ops_helper.str.isidentifier (Runtime class dictionary)