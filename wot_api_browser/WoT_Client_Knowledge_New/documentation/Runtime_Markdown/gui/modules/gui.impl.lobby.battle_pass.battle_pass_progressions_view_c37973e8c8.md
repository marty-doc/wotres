# gui.impl.lobby.battle_pass.battle_pass_progressions_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.battle_pass_progressions_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:38

## Objects

### gui.impl.lobby.battle_pass.battle_pass_progressions_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/battle_pass_progressions_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 90, 
  "attribute_names": [
    "AccountSettings", 
    "ActionTypes", 
    "Array", 
    "BATTLE_PASS_RANDOM_QUEST_BONUS_NAME", 
    "BATTLE_PASS_TICKETS_EVENT", 
    "BattlePassConsts", 
    "BattlePassProgressionsViewModel", 
    "BattlePassSounds", 
    "BattlePassState", 
    "BattlePassStorageKeys", 
    "ChapterState", 
    "ChapterStates", 
    "ChapterType", 
    "CurrencyBP", 
    "EVENT_BUS_SCOPE", 
    "FinalReward", 
    "IBattlePassController", 
    "ICollectionsSystemController", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "ISettingsCore", 
    "IWalletController", 
    "LAST_BATTLE_PASS_POINTS_SEEN", 
    "MIN_LEVEL", 
    "Notifiable", 
    "PeriodicNotifier", 
    "ProgressionPresenter", 
    "R", 
    "RewardLevelModel", 
    "SimpleNotifier", 
    "SkillModel", 
    "TOOLTIPS_CONSTANTS", 
    "VIEW_ALIAS", 
    "ViewComponent", 
    "ViewID", 
    "Views", 
    "_CHAPTER_STATES", 
    "_FREE_POINTS_INDEX", 
    "_bpRes", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "events", 
    "fillCollectionModel", 
    "fillVehicleInfo", 
    "findFirst", 
    "first", 
    "g_eventBus", 
    "g_playerEvents", 
    "getAttachmentsSetInfoForChapter", 
    "getBattlePassCoinProductsUrl", 
    "getBattlePassTalerProductsUrl", 
    "getChapterType", 
    "getDataByTankman", 
    "getExtraInfoPageURL", 
    "getFinalTankmen", 
    "getInfoPageURL", 
    "getRewardSourceByType", 
    "getSingleVehicleForCustomization", 
    "getStyleForChapter", 
    "getTimeExpirations", 
    "getVehicleByIntCD", 
    "getVehicleCDForStyle", 
    "getVehicleInfoForChapter", 
    "isSeasonEndingSoon", 
    "itemgetter", 
    "loadCollectionsFromBattlePass", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "packSpecialTooltipData", 
    "partial", 
    "replaceNoneKwargsModel", 
    "showBattlePass", 
    "showBattlePassHowToEarnPointsView", 
    "showBattlePassTankmenVoiceover", 
    "showBrowserOverlayView", 
    "showFinalRewardPreviewBattlePassState", 
    "showShop", 
    "typing", 
    "updateBuyAnimationFlag", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVATECHAPTER", 
    "BUY", 
    "BUYLEVEL", 
    "NOACTION", 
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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.BATTLE_PASS_RANDOM_QUEST_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

randomQuestToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.BATTLE_PASS_TICKETS_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassConsts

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CONFIRM_BUY", 
    "HOLIDAY_REWARD_SCREEN", 
    "HOLIDAY_TASKS_ENTER", 
    "HOLIDAY_TASKS_EXIT", 
    "HOLIDAY_VOICEOVER_STOP", 
    "REGULAR_VOICEOVER_STOP", 
    "REWARD_SCREEN", 
    "SPECIAL_TASKS_ENTER", 
    "SPECIAL_TASKS_EXIT", 
    "TANK_POINTS_CAP", 
    "TASKS_ENTER", 
    "TASKS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "VIDEO_STOP", 
    "VOICEOVER_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassStorageKeys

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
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
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward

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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.LAST_BATTLE_PASS_POINTS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBattlePassPointsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.R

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "DISABLED", 
    "NOT_CHOSEN", 
    "NOT_REACHED", 
    "REACHED", 
    "_initialize", 
    "freeRewardItems", 
    "getFreeRewardItemsType", 
    "getIsFreeRewardChoiceEnabled", 
    "getIsPaidRewardChoiceEnabled", 
    "getIsRare", 
    "getLevel", 
    "getLevelPoints", 
    "getNeedTakeFree", 
    "getNeedTakePaid", 
    "getPaidRewardItemsType", 
    "getState", 
    "paidRewardItems", 
    "setIsFreeRewardChoiceEnabled", 
    "setIsPaidRewardChoiceEnabled", 
    "setIsRare", 
    "setLevel", 
    "setLevelPoints", 
    "setNeedTakeFree", 
    "setNeedTakePaid", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.freeRewardItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getFreeRewardItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsFreeRewardChoiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsPaidRewardChoiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsRare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getNeedTakeFree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getNeedTakePaid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getPaidRewardItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.paidRewardItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsFreeRewardChoiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsPaidRewardChoiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsRare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setNeedTakeFree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setNeedTakePaid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsZero", 
    "getName", 
    "setIsZero", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.getIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.setIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.VIEW_ALIAS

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view._FREE_POINTS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view._bpRes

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

### gui.impl.lobby.battle_pass.battle_pass_progressions_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.fillCollectionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getBattlePassCoinProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getBattlePassTalerProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getChapterType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getExtraInfoPageURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getFinalTankmen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getInfoPageURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getRewardSourceByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getStyleForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getTimeExpirations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getVehicleByIntCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.loadCollectionsFromBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.packSpecialTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialReward, specialRewardItems, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.showBattlePassHowToEarnPointsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.updateBuyAnimationFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_progressions_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsPaidRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.paidRewardItems (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getNeedTakeFree (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsRare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getFreeRewardItemsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.freeRewardItems (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setNeedTakeFree (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsRare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getPaidRewardItemsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsPaidRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setIsFreeRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setNeedTakePaid (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.setLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getNeedTakePaid (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.RewardLevelModel.getIsFreeRewardChoiceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ActionTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.CurrencyBP._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.setName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.getName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ChapterState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.FinalReward._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setStyleTaken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onBPTalerUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onOpenShopClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onGoToChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onSelectTokenUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onCollectionsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setProgressiveStyleWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButton (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__resetRewardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onTicketsCountUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__openCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setBattlePassIntroShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButtons (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onTakeClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateProgressData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setStyleWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onRewardSelectChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onTicketsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setExpirations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__showCoinsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__resetRewardSelectButtons (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateActionType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onChapterActivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onPurchaseLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setFinalRewardsWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onProgressiveStylePreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setCharacterWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__loadUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setShowBuyAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__getRewardLevelState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__showPointsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateWalletAvailability (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__showTickets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__resetReplaceRewardAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onPointsInfoClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onStyleBonusPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setCharacterModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onBattlePassSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onFinalRewardPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onAboutClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__stopVoiceovers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__getFinalTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onBattlePassBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__resetLevelAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__updateLevelState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__resetBuyAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__setAttachmentSetWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.ProgressionPresenter._ProgressionPresenter__onTakeAllClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_pass.common_view_model.CommonViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getFreeFinalRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousPotentialLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setFreePointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPotentialLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.widgetFinalRewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getFreePointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsStyleTaken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsStyleTaken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getCurrentPointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getStarterPackRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.widget3dStyle (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setHasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getShowLevelsAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setFreeFinalRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getWidget3dStyleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPaidFinalRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousPotentialLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getFreePointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPaidFinalRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousFreePointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setShowLevelsAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousPointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPaidFinalRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getActionType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.awardsWidget (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPotentialLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.starterPackRewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getAwardsWidgetType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousFreePointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setCurrentPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getFreeFinalRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousFreePointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getIsChooseDeviceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getShowReplaceRewardsAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setFreePointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setShowReplaceRewardsAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsChooseDeviceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getPreviousPointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setIsStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getWidgetFinalRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setShowBuyAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.levels (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getCurrentPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getLevelsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setPreviousFreePointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setCurrentPointsInLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.chapterCharacter (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setActionType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getShowBuyAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getHasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.BattlePassProgressionsViewModel.getChapterCharacterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_progressions_view.PeriodicNotifier - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_progressions_view.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)