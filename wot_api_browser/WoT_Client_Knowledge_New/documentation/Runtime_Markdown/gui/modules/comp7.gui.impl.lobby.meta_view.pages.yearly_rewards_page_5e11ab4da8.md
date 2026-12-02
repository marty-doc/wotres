# comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:19

## Objects

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AccountSettings", 
    "AdditionalRewardsTooltip", 
    "BannerState", 
    "CACHE_SYNC_REASON", 
    "CrewMembersTooltip", 
    "FifthRankTooltip", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "GeneralRankTooltip", 
    "GuiSettingsBehavior", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IItemsCache", 
    "ISettingsCore", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "ProgressionItemBaseModel", 
    "R", 
    "Rank", 
    "RewardsState", 
    "SEASONS_NUMBERS_BY_NAME", 
    "SeasonName", 
    "SeasonPointModel", 
    "SeasonPointState", 
    "SeasonPointTooltip", 
    "SixthRankTooltip", 
    "Style3dTooltip", 
    "VehicleRolesTooltipView", 
    "YearState", 
    "YearlyRewardsCardModel", 
    "YearlyRewardsModel", 
    "YearlyRewardsPage", 
    "_DEFAULT_PREVIEW_VEHICLE", 
    "_SeasonPointsGenerator", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "dependency", 
    "fillVehicleModel", 
    "findFirst", 
    "first", 
    "getPlayerDivision", 
    "getPlayerDivisionByRating", 
    "getProgressionYearState", 
    "getRankDivisions", 
    "getRankEnumValue", 
    "getSeasonNameEnum", 
    "getStylePreviewVehicle", 
    "hasAvailableOfferYearlyRewardGiftTokens", 
    "hasYearlyRewardToken", 
    "makeVehicleTypeCompDescrByName", 
    "packYearlyRewardMetaView", 
    "partial", 
    "seasonPointsCodeBySeasonNumber", 
    "setDivisionData", 
    "setElitePercentage", 
    "setRankData", 
    "showComp7MetaRootTab", 
    "showComp7StylePreview", 
    "showComp7YearlyRewardsSelectionWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "NOTACCRUEDREWARDS", 
    "REWARDSRECEIVED", 
    "REWARDSSELECTIONAVAILABLE", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getDivisions", 
    "getDivisionsType", 
    "getFrom", 
    "getRank", 
    "getTo", 
    "setDivisions", 
    "setFrom", 
    "setRank", 
    "setTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLAIMED", 
    "GUARANTEED", 
    "NOTAVAILABLE", 
    "POSSIBLE", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getSeason", 
    "getState", 
    "setSeason", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACHIEVED", 
    "NOTACHIEVED", 
    "POSSIBLE", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SeasonPointTooltip__comp7Controller", 
    "_SeasonPointTooltip__params", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Style3dTooltip__c11nService", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleId, vehiclesStr, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getRewards", 
    "getRewardsState", 
    "getRewardsType", 
    "getSeasonPoints", 
    "getSeasonPointsType", 
    "getVehicleType", 
    "setRewards", 
    "setRewardsState", 
    "setSeasonPoints", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPointsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewardsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getBannerState", 
    "getCards", 
    "getCardsType", 
    "getCurrentRank", 
    "getHasDataError", 
    "getIsQualificationActive", 
    "getRanks", 
    "getRanksType", 
    "getTopPercentage", 
    "getWithIntro", 
    "onGoToRewardsSelection", 
    "onGoToStylePreview", 
    "onGoToVehiclePreview", 
    "onIntroViewed", 
    "setBannerState", 
    "setCards", 
    "setCurrentRank", 
    "setHasDataError", 
    "setIsQualificationActive", 
    "setRanks", 
    "setTopPercentage", 
    "setWithIntro"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getHasDataError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getIsQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getWithIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setHasDataError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setIsQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setWithIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_YearlyRewardsPage__areActualSeasonPointsReceived", 
    "_YearlyRewardsPage__bonusData", 
    "_YearlyRewardsPage__c11nService", 
    "_YearlyRewardsPage__comp7Controller", 
    "_YearlyRewardsPage__fillRewards", 
    "_YearlyRewardsPage__getRewardStateForCard", 
    "_YearlyRewardsPage__isYearlyAnimationSeen", 
    "_YearlyRewardsPage__itemsCache", 
    "_YearlyRewardsPage__onConfigChanged", 
    "_YearlyRewardsPage__onEntitlementsUpdated", 
    "_YearlyRewardsPage__onGoToRewardsSelection", 
    "_YearlyRewardsPage__onQualificationStateUpdated", 
    "_YearlyRewardsPage__onRankUpdated", 
    "_YearlyRewardsPage__onRanksConfigChanged", 
    "_YearlyRewardsPage__onRewardsConfigChanged", 
    "_YearlyRewardsPage__onSeasonPointsReloaded", 
    "_YearlyRewardsPage__onSeasonPointsUpdated", 
    "_YearlyRewardsPage__onStylePreviewOpen", 
    "_YearlyRewardsPage__onSyncCompleted", 
    "_YearlyRewardsPage__onVehiclePreviewOpen", 
    "_YearlyRewardsPage__setCardSeasonPoints", 
    "_YearlyRewardsPage__setCardVehicleData", 
    "_YearlyRewardsPage__setCards", 
    "_YearlyRewardsPage__setCommonData", 
    "_YearlyRewardsPage__setInitialAnimationViewed", 
    "_YearlyRewardsPage__setLegendData", 
    "_YearlyRewardsPage__setSeasonData", 
    "_YearlyRewardsPage__setYearlyAnimationSeen", 
    "_YearlyRewardsPage__settingsCore", 
    "_YearlyRewardsPage__showStylePreview", 
    "_YearlyRewardsPage__tooltips", 
    "_YearlyRewardsPage__updateAllData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardModel, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardSeasonPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cardModel, cardSeasonPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setLegendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__showStylePreview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__updateAllData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._DEFAULT_PREVIEW_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

uk:GB91_Super_Conqueror

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SeasonPointsGenerator__comp7Controller", 
    "_SeasonPointsGenerator__composePointsStates", 
    "_SeasonPointsGenerator__getAchievedPoints", 
    "getNext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__composePointsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areActualSeasonPointsReceived)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__getAchievedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator.getNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getPlayerDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getPlayerDivisionByRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getProgressionYearState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeController, yearStateClazz)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getRankDivisions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rank, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getRankEnumValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (division)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getStylePreviewVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.hasAvailableOfferYearlyRewardGiftTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.hasYearlyRewardToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.packYearlyRewardMetaView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.partial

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.seasonPointsCodeBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.setDivisionData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.setElitePercentage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.showComp7StylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.showComp7YearlyRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator.getNext (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__composePointsStates (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__getAchievedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setWithIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getWithIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setHasDataError (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setBannerState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getBannerState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getHasDataError (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanksType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.vehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPointsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isReady (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.packSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.storages (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.options (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setLegendData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__showStylePreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setSeasonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCommonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__updateAllData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getTo (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setTo (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisionsType (Runtime class dictionary)