# fun_random.gui.impl.lobby.common.fun_view_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.common.fun_view_helpers
- **Objects:** 222
- **Updated:** 2026-12-02 10:59:37

## Objects

### fun_random.gui.impl.lobby.common.fun_view_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "AccountSettings", 
    "Any", 
    "BlueprintBonusTypes", 
    "BonusUIPacker", 
    "CardState", 
    "Customization3Dand2DbonusUIPacker", 
    "Dict", 
    "EventBannerState", 
    "ExtendedBlueprintBonusUIPacker", 
    "FEP_CATEGORY", 
    "FUN_RANDOM_INF_PROGR_PREV_COMPLETE_COUNT", 
    "FUN_RANDOM_INF_PROGR_PREV_COUNTER", 
    "FUN_RANDOM_MAPPING", 
    "FUN_RANDOM_PROGRESSION", 
    "FUN_RANDOM_PROGR_PREV_COUNTER", 
    "FunAccountSettings", 
    "FunRandomLootBoxTokenBonusPacker", 
    "FunRandomLootBoxVehiclesBonusUIPacker", 
    "FunRandomProgressionStage", 
    "FunRandomProgressionStatus", 
    "FunRandomQuestCardModel", 
    "FunRandomRewardLootBoxTokenBonusPacker", 
    "FunSubModesState", 
    "IItemsCache", 
    "LOOTBOX_TYPE", 
    "List", 
    "LootBoxTokensBonus", 
    "Optional", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "RARITY_ORDER", 
    "RARITY_VALUES", 
    "Rarity", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusPacker", 
    "Tuple", 
    "Union", 
    "VehiclesBonusUIPacker", 
    "_EVENT_STATE_MAP", 
    "_PERFORMANCE_GROUP_TO_RISK_ENUM", 
    "_PROGRESSION_STATUS_MAP", 
    "_getStageRarity", 
    "_packConditions", 
    "_packStage", 
    "_packTriggers", 
    "absolute_import", 
    "backport", 
    "defineProgressionStatus", 
    "dependency", 
    "findFirst", 
    "first", 
    "getCompensatedFunRandomBonusPacker", 
    "getConditionText", 
    "getDefaultBonusPackersMap", 
    "getFormattedTimeLeft", 
    "getFunRandomBonusPacker", 
    "getFunRandomEventState", 
    "getFunRandomSpecialBonusPacker", 
    "math_utils", 
    "mergeBonuses", 
    "packAdditionalRewards", 
    "packBonusModelAndTooltipData", 
    "packBonuses", 
    "packFullInfiniteProgressionConditions", 
    "packFullProgressionConditions", 
    "packInfiniteProgressionConditions", 
    "packInfiniteProgressionStage", 
    "packInfiniteProgressionState", 
    "packPerformanceAlertInfo", 
    "packProgressionActiveStage", 
    "packProgressionConditions", 
    "packProgressionStages", 
    "packProgressionState", 
    "packQuestTooltip", 
    "packStageRewards", 
    "packTrigger", 
    "sortFunProgressionBonuses", 
    "time_formatters", 
    "toRomanRangeString"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Resources and Configuration, Security and Validation

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BlueprintBonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.CardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.CardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.CardState"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker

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

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### fun_random.gui.impl.lobby.common.fun_view_helpers.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.Dict"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FEP_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEPLootBoxes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_INF_PROGR_PREV_COMPLETE_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomInfProgressionPrevCompleteCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_INF_PROGR_PREV_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomInfProgressionPrevCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_PROGRESSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_PROGR_PREV_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomProgressionPrevCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettings", 
    "_setSettings", 
    "getIsTriggerCompletionSeen", 
    "setIsTriggerCompletionSeen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.getIsTriggerCompletionSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, triggerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.setIsTriggerCompletionSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, triggerID, isSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, model, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconSize, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface, File System and Packages

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getCurrentPoints", 
    "getIsCompleted", 
    "getMaximumPoints", 
    "getRarity", 
    "getRequiredPoints", 
    "getRewards", 
    "getRewardsType", 
    "setCurrentPoints", 
    "setIsCompleted", 
    "setMaximumPoints", 
    "setRarity", 
    "setRequiredPoints", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getMaximumPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRequiredPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setMaximumPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRequiredPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_FINAL", 
    "ACTIVE_INFINITE_FINAL", 
    "ACTIVE_INFINITE_RESETTABLE", 
    "ACTIVE_RESETTABLE", 
    "COMPLETED_FINAL", 
    "COMPLETED_RESETTABLE", 
    "DISABLED", 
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

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getAltBonusCount", 
    "getAnimateCompletion", 
    "getCurrentProgress", 
    "getDescription", 
    "getMainBonusCount", 
    "getQuestCondition", 
    "getState", 
    "getTotalPoints", 
    "getTotalProgress", 
    "getTriggerId", 
    "setAltBonusCount", 
    "setAnimateCompletion", 
    "setCurrentProgress", 
    "setDescription", 
    "setMainBonusCount", 
    "setQuestCondition", 
    "setState", 
    "setTotalPoints", 
    "setTotalProgress", 
    "setTriggerId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAltBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAnimateCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getMainBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getQuestCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTriggerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAltBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAnimateCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setMainBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setQuestCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTriggerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconSize, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker"
}

**Additional Topics:** User Interface, File System and Packages, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication

### fun_random.gui.impl.lobby.common.fun_view_helpers.LOOTBOX_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fep_{0}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.List"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum"
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EPIC", 
    "LEGENDARY", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker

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

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.impl.lobby.common.fun_view_helpers._getStageRarity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers._packConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionModel, statusTimer, text, triggers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers._packStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers._packTriggers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (triggers, cardsModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.defineProgressionStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.getCompensatedFunRandomBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.getConditionText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rootStrPath, levels)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### fun_random.gui.impl.lobby.common.fun_view_helpers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomEventState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomSpecialBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.packAdditionalRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.common.fun_view_helpers.packBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, showCount, isSpecial)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.packFullInfiniteProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeUserName, progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packFullProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeUserName, progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packPerformanceAlertInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Statistics and Analytics

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionActiveStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionStages

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packQuestTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipModel, progression, assetsPointer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### fun_random.gui.impl.lobby.common.fun_view_helpers.packStageRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.packTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cardModel, trigger)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.common.fun_view_helpers.sortFunProgressionBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.impl.lobby.common.fun_view_helpers.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.CardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.CardState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.CardState._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.getIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.setIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Dict - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.Dict._gorg (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker - **INHERITS** -> fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.format (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple._gorg (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker - **INHERITS** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.List - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.List._gorg (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAnimateCompletion (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTriggerId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setState (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setCurrentProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAltBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getQuestCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setQuestCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAnimateCompletion (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getCurrentProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTriggerId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getMainBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setMainBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAltBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers - **IMPORTS** -> math_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRarity (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRarity (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getIsCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setIsCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRequiredPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRequiredPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewardsType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus._member_type_ (Runtime class dictionary)