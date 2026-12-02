# comp7.gui.impl.lobby.rewards_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.rewards_screen
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:21

## Objects

### comp7.gui.impl.lobby.rewards_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "AccountSettings", 
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "COMP7_LAST_MASKOT_WITH_SEEN_REWARD", 
    "COMP7_LAST_SEASON_WITH_SEEN_REWARD", 
    "COMP7_MASKOT_ID", 
    "Comp7SelectableRewardManager", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "LobbyNotificationWindow", 
    "MetaRootViews", 
    "QualificationRewardsView", 
    "QualificationRewardsWindow", 
    "R", 
    "RanksRewardsView", 
    "RanksRewardsWindow", 
    "RewardsScreenModel", 
    "SELECTABLE_BONUS_NAME", 
    "SeasonName", 
    "SeasonResult", 
    "SelectedRewardsView", 
    "SelectedRewardsWindow", 
    "ShopControllerStatus", 
    "ShopInfoType", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "TokensRewardsView", 
    "TokensRewardsWindow", 
    "TooltipData", 
    "Type", 
    "VehicleRolesTooltipView", 
    "VehicleVideoSounds", 
    "VehiclesBonus", 
    "VideoState", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowLayer", 
    "Windowing", 
    "YearlyRewardsView", 
    "YearlyRewardsWindow", 
    "_BaseRewardsView", 
    "_BonusData", 
    "_MAIN_REWARDS", 
    "_MAX_MAIN_REWARDS_COUNT", 
    "_QuestRewardsView", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "comp7_prb_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "copy", 
    "dependency", 
    "event_dispatcher", 
    "fillIntsArray", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "findFirst", 
    "first", 
    "getPeriodicQuestsByDivision", 
    "getSeasonNameEnum", 
    "getYearlyRewardsRank", 
    "logging", 
    "namedtuple", 
    "packQualificationRewardsQuestBonuses", 
    "packRanksRewardsQuestBonuses", 
    "packSelectedRewardsBonuses", 
    "packTokensRewardsQuestBonuses", 
    "packYearlyRewardVehicleBonuses", 
    "packYearlyRewardsBonuses", 
    "parseComp7RanksQuestID", 
    "seasonPointsCodeBySeasonNumber", 
    "shared_events", 
    "switchVideoOverlaySoundFilter", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AccountSettings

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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip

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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

### comp7.gui.impl.lobby.rewards_screen.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.COMP7_LAST_MASKOT_WITH_SEEN_REWARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LastMaskotWithSeenReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.COMP7_LAST_SEASON_WITH_SEEN_REWARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LastSeasonWithSeenReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.COMP7_MASKOT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCountPerToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller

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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.MetaRootViews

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

### comp7.gui.impl.lobby.rewards_screen.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.MetaRootViews"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_QualificationRewardsView__divisions", 
    "_QualificationRewardsView__getDivisions", 
    "_QualificationRewardsView__getRanks", 
    "_QualificationRewardsView__hasShopProduct", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, divisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__hasShopProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

**Additional Topics:** Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._setProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_RanksRewardsView__comp7Controller", 
    "_RanksRewardsView__division", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getType", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._setProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalRewards", 
    "getAdditionalRewardsType", 
    "getDivision", 
    "getHasNextScreen", 
    "getHasRankInactivity", 
    "getHasYearlyVehicle", 
    "getMainRewards", 
    "getMainRewardsType", 
    "getQualificationBattles", 
    "getQualificationBattlesType", 
    "getRank", 
    "getRankList", 
    "getRankListType", 
    "getSeasonName", 
    "getSeasonsResults", 
    "getSeasonsResultsType", 
    "getShopInfoType", 
    "getShowSeasonResults", 
    "getTokensCount", 
    "getType", 
    "getVehicleType", 
    "getVideoState", 
    "onChangeType", 
    "onClose", 
    "onOpenNextScreen", 
    "onOpenShop", 
    "onVideoStateChange", 
    "setAdditionalRewards", 
    "setDivision", 
    "setHasNextScreen", 
    "setHasRankInactivity", 
    "setHasYearlyVehicle", 
    "setMainRewards", 
    "setQualificationBattles", 
    "setRank", 
    "setRankList", 
    "setSeasonName", 
    "setSeasonsResults", 
    "setShopInfoType", 
    "setShowSeasonResults", 
    "setTokensCount", 
    "setType", 
    "setVideoState", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasYearlyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattlesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResultsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShopInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShowSeasonResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVideoState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setAdditionalRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasYearlyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRankList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShopInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShowSeasonResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setVideoState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonName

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

### comp7.gui.impl.lobby.rewards_screen.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonName"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getRank", 
    "getSeasonName", 
    "getSeasonPointsCount", 
    "setRank", 
    "setSeasonName", 
    "setSeasonPointsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.ShopInfoType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISCOUNT", 
    "NONE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.ShopInfoType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ShopInfoType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_screen.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokensRewardsView__isSelectableReward", 
    "_TokensRewardsView__onOpenNextScreen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__isSelectableReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__onOpenNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getMainRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._setProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView.willOpenRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "DIVISION", 
    "QUALIFICATIONRANK", 
    "QUALIFICATIONREWARDS", 
    "RANK", 
    "RANKREWARDS", 
    "SELECTEDREWARDS", 
    "TOKENSREWARDS", 
    "YEARLYREWARDS", 
    "YEARLYVEHICLE", 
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

### comp7.gui.impl.lobby.rewards_screen.Type._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.VehicleVideoSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "END", 
    "PAUSE", 
    "RESUME", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.VideoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ENDED", 
    "NOTSTARTED", 
    "PAUSED", 
    "RESUMED", 
    "STARTED", 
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

### comp7.gui.impl.lobby.rewards_screen.VideoState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VideoState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_YearlyRewardsView__bonuses", 
    "_YearlyRewardsView__comp7Controller", 
    "_YearlyRewardsView__hasOfferReward", 
    "_YearlyRewardsView__hasYearlyVehicle", 
    "_YearlyRewardsView__itemsCache", 
    "_YearlyRewardsView__offersDataProvider", 
    "_YearlyRewardsView__onChangeType", 
    "_YearlyRewardsView__onOffersUpdated", 
    "_YearlyRewardsView__onOpenNextScreen", 
    "_YearlyRewardsView__onVideoStateChange", 
    "_YearlyRewardsView__onWindowAccessibilityChanged", 
    "_YearlyRewardsView__updateSeasonsResults", 
    "_YearlyRewardsView__updateYearlyVehicle", 
    "_YearlyRewardsView__willOpenRewardsSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "createToolTip", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onChangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onVideoStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getMainRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.willOpenRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView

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
    "_bonusData", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonusData", 
    "_packBonuses", 
    "_setRewards", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getMainRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BonusData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BonusData(bonus, tooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._BonusData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._BonusData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BonusData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._BonusData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BonusData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._BonusData.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._BonusData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._MAX_MAIN_REWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_QuestRewardsView__goToShop", 
    "_QuestRewardsView__onOpenShop", 
    "_QuestRewardsView__onShopStatusUpdated", 
    "_QuestRewardsView__onSpaceUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_comp7Controller", 
    "_comp7ShopController", 
    "_getEvents", 
    "_onLoading", 
    "_setProductsData", 
    "_spaceSwitchController"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__goToShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onOpenShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onShopStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onSpaceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._setProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.getPeriodicQuestsByDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Timers and Scheduling

### comp7.gui.impl.lobby.rewards_screen.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.getYearlyRewardsRank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.packQualificationRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.packRanksRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.packSelectedRewardsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.packTokensRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.packYearlyRewardVehicleBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.rewards_screen.packYearlyRewardsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.parseComp7RanksQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.seasonPointsCodeBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_screen.switchVideoOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.rewards_screen.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__hasShopProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.Type - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.Type - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Type._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOffersUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onVideoStateChange (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onChangeType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._getType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonusData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehicleVideoSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ShopInfoType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ShopInfoType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ShopInfoType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BonusData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen._BonusData.bonus (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen._BonusData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BonusData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._BonusData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onOpenShop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onShopStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__goToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onSpaceUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> Windowing (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__isSelectableReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIconLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentCycle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentWins (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentDays (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setQualificationBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankListType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattlesType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVideoState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.vehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShowSeasonResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRankList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShopInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setAdditionalRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setVideoState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShopInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setMainRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResultsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShowSeasonResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VideoState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VideoState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VideoState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TooltipData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.TooltipData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow.load (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow._getParent (Runtime class dictionary)