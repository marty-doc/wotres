# gui.impl.lobby.battle_pass.post_progression_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.post_progression_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:42

## Objects

### gui.impl.lobby.battle_pass.post_progression_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/post_progression_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLE_PASS_TICKETS_EVENT", 
    "BattlePassConsts", 
    "ChapterSimpleModel", 
    "ChapterState", 
    "ChapterStatus", 
    "CurrencyBP", 
    "IBattlePassController", 
    "ICollectionsSystemController", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "IntEnum", 
    "LAST_BATTLE_PASS_CYCLES_SEEN", 
    "LAST_BATTLE_PASS_POINTS_SEEN", 
    "LevelModel", 
    "PostProgressionPresenter", 
    "PostProgressionStatus", 
    "PostProgressionViewModel", 
    "R", 
    "VIEW_ALIAS", 
    "ViewComponent", 
    "ViewID", 
    "Views", 
    "_AnimationState", 
    "_CHAPTER_STATUSES", 
    "absolute_import", 
    "dependency", 
    "fillCollectionModel", 
    "first", 
    "g_playerEvents", 
    "getBattlePassCoinProductsUrl", 
    "getBattlePassTalerProductsUrl", 
    "getInfoPageURL", 
    "loadCollectionsFromBattlePass", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showBattlePassHowToEarnPointsView", 
    "showBattlePassTankmenVoiceover", 
    "showBrowserOverlayView", 
    "showShop", 
    "time_utils", 
    "unique", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.BATTLE_PASS_TICKETS_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.BattlePassConsts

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getChapterID", 
    "getChapterStatus", 
    "getIsBattlePassPurchased", 
    "getIsRegular", 
    "setChapterID", 
    "setChapterStatus", 
    "setIsBattlePassPurchased", 
    "setIsRegular"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getChapterStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getIsBattlePassPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getIsRegular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setChapterStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setIsBattlePassPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setIsRegular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterState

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOTSTARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP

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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.post_progression_view.IS_BATTLE_PASS_COLLECTION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isCollectionSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.IntEnum._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.IntEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LAST_BATTLE_PASS_CYCLES_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBattlePassCyclesSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getLevelPoints", 
    "getRewards", 
    "getRewardsType", 
    "setLevel", 
    "setLevelPoints", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.LevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_PostProgressionPresenter__battlePass", 
    "_PostProgressionPresenter__checkBattlePassState", 
    "_PostProgressionPresenter__claimRewards", 
    "_PostProgressionPresenter__collectionsSystem", 
    "_PostProgressionPresenter__fillModel", 
    "_PostProgressionPresenter__getChapterStatus", 
    "_PostProgressionPresenter__getLevelModel", 
    "_PostProgressionPresenter__getPostProgressionStatus", 
    "_PostProgressionPresenter__getTankmenScreenID", 
    "_PostProgressionPresenter__itemsCache", 
    "_PostProgressionPresenter__lootBoxes", 
    "_PostProgressionPresenter__onBPTalerUpdated", 
    "_PostProgressionPresenter__onBattlePassBought", 
    "_PostProgressionPresenter__onCycleCompleted", 
    "_PostProgressionPresenter__onPointsUpdated", 
    "_PostProgressionPresenter__onProgressAchieved", 
    "_PostProgressionPresenter__openCollection", 
    "_PostProgressionPresenter__saveLastCycle", 
    "_PostProgressionPresenter__saveLastProgress", 
    "_PostProgressionPresenter__showCoinsShop", 
    "_PostProgressionPresenter__showInfoPage", 
    "_PostProgressionPresenter__showPointsInfo", 
    "_PostProgressionPresenter__showTalers", 
    "_PostProgressionPresenter__showTankmen", 
    "_PostProgressionPresenter__showTickets", 
    "_PostProgressionPresenter__updateBalance", 
    "_PostProgressionPresenter__updateChapters", 
    "_PostProgressionPresenter__updateCollections", 
    "_PostProgressionPresenter__updatePostProgressionData", 
    "_PostProgressionPresenter__updateProgression", 
    "_PostProgressionPresenter__updateRewardChoice", 
    "_PostProgressionPresenter__updateTicketInfo", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "getTooltipData", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__checkBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__claimRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getChapterStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getLevelModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getPostProgressionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onBPTalerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onBattlePassBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onCycleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onProgressAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__openCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__saveLastCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__saveLastProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showCoinsShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showPointsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTalers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTickets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updatePostProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateRewardChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateTicketInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "LOCKED", 
    "PAUSED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_initialize", 
    "awardsWidget", 
    "getAwardsWidgetType", 
    "getChapterID", 
    "getChapters", 
    "getChaptersType", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getCyclesCompletedCount", 
    "getEndDate", 
    "getLevels", 
    "getLevelsType", 
    "getPostProgressionStatus", 
    "getPreviousCyclesCompletedCount", 
    "getPreviousLevel", 
    "getPreviousLevelPoints", 
    "onClose", 
    "onCycleCompleted", 
    "onOpenChaptersBuyView", 
    "onOpenInfoPage", 
    "onOpenPointsInfo", 
    "onProgressAchieved", 
    "setChapterID", 
    "setChapters", 
    "setCurrentLevel", 
    "setCurrentLevelPoints", 
    "setCyclesCompletedCount", 
    "setEndDate", 
    "setLevels", 
    "setPostProgressionStatus", 
    "setPreviousCyclesCompletedCount", 
    "setPreviousLevel", 
    "setPreviousLevelPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.awardsWidget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getAwardsWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChaptersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCurrentLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPostProgressionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCurrentLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPostProgressionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.post_progression_view.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view.ViewID"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view._AnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NEW_CYCLE_STATE", 
    "NEW_PROGRESS_STATE", 
    "NORMAL_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view._AnimationState._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.post_progression_view._AnimationState"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.post_progression_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.getBattlePassCoinProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.post_progression_view.getBattlePassTalerProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.post_progression_view.loadCollectionsFromBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.showBattlePassHowToEarnPointsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.showBattlePassTankmenVoiceover

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.post_progression_view.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.post_progression_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.battle_pass.post_progression_view.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ViewID - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.setLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.LevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.LevelModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.IntEnum - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showCoinsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updatePostProgressionData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onProgressAchieved (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onCycleCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showPointsInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getPostProgressionStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__saveLastCycle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTalers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showTickets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__claimRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__openCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getChapterStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__saveLastProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onBPTalerUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateTicketInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateRewardChoice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__checkBattlePassState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__getLevelModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__onBattlePassBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__showInfoPage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionPresenter._PostProgressionPresenter__updateChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view._AnimationState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view._AnimationState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view._AnimationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.CurrencyBP._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.awardsWidget (Runtime property descriptor)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCurrentLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPostProgressionStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getAwardsWidgetType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getLevelsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPostProgressionStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChaptersType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.PostProgressionViewModel.setCurrentLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getIsRegular (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getChapterStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setIsRegular (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setChapterStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.ChapterSimpleModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.post_progression_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.post_progression_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)