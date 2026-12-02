# gui.impl.auxiliary.collections_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.auxiliary.collections_helper
- **Objects:** 158
- **Updated:** 2026-12-02 11:06:01

## Objects

### gui.impl.auxiliary.collections_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/auxiliary/collections_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BattlePassCoinBonusPacker", 
    "BonusUIPacker", 
    "COLLECTION_ITEM_BONUS_NAME", 
    "CollectionItemBonusPacker", 
    "Currency", 
    "CurrencyBonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationsBonusPacker", 
    "ICollectionsSystemController", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RewardModel", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateBonusPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "fillCollectionModel", 
    "getCollectionsBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getItemName", 
    "getItemResKey", 
    "getRecruitInfo", 
    "replace_none_kwargs", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.AccountSettings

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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.auxiliary.collections_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.auxiliary.collections_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.impl.auxiliary.collections_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.collections_helper.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker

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

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.auxiliary.collections_helper.BonusUIPacker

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

### gui.impl.auxiliary.collections_helper.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.COLLECTION_ITEM_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionItem

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.Currency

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

### gui.impl.auxiliary.collections_helper.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.auxiliary.collections_helper.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker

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

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker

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

### gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.auxiliary.collections_helper.IS_BATTLE_PASS_COLLECTION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isCollectionSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.auxiliary.collections_helper.R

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

### gui.impl.auxiliary.collections_helper.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.RewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getItem", 
    "getUserName", 
    "setIcon", 
    "setItem", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.RewardModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker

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

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TOOLTIPS_CONSTANTS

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

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker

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

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData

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

### gui.impl.auxiliary.collections_helper.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.fillCollectionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.collections_helper.getCollectionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.getItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.getItemResKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.collections_helper.replace_none_kwargs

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

**Additional Topics:** User Interface

## Relationships

- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker - **INHERITS** -> gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TooltipData._make (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TooltipData._asdict (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TooltipData._replace (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.collections_helper.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.setItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.getItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._pack (Runtime class dictionary)