# comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page
- **Objects:** 183
- **Updated:** 2026-12-02 10:58:19

## Objects

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BonusModel", 
    "COMP7_UI_SECTION", 
    "COMP7_WEEKLY_QUESTS_PAGE_TOKENS_COUNT", 
    "ChoiceRewardState", 
    "Comp7WeeklyQuestPacker", 
    "IComp7Controller", 
    "IComp7WeeklyQuestsController", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "ProgressPointsModel", 
    "R", 
    "WeeklyQuestsPage", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "isWeeklyRewardClaimable", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "packQuestBonuses", 
    "packTokensRewardsQuestBonuses", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BackportTooltipWindow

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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.COMP7_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.COMP7_WEEKLY_QUESTS_PAGE_TOKENS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7WeeklyQuestsPageTokensCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CLAIMED", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getRewards", 
    "getRewardsType", 
    "setCount", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyQuestsPage__comp7Controller", 
    "_WeeklyQuestsPage__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsPage__getClaimWeeklyRewardButtonState", 
    "_WeeklyQuestsPage__onAnimationEnd", 
    "_WeeklyQuestsPage__onGoToRewardsSelection", 
    "_WeeklyQuestsPage__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsPage__setProgressAnimationToBeShown", 
    "_WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast", 
    "_WeeklyQuestsPage__tooltipDataById", 
    "_WeeklyQuestsPage__updateData", 
    "_WeeklyQuestsPage__updateProgressPointModels", 
    "_WeeklyQuestsPage__updateQuestCardModels", 
    "_WeeklyQuestsPage__updateRewardsInTooltips", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, numCompletedBattleQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (weeklyQuests, questsPerWeek)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenQuests, numBattleQuestsToCompleteByTokenQuestIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sortedBattleQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, packedBonuses, tooltipsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.getComp7BonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.isWeeklyRewardClaimable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.isWeeklyRewardClaimed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.packTokensRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.showComp7WeeklyQuestsRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIsCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getProbability (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setProbability (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIsCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState._member_type_ (Runtime class dictionary)