# gui.impl.lobby.seniority_awards.seniority_reward_award_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.seniority_reward_award_view
- **Objects:** 226
- **Updated:** 2026-12-02 11:13:16

## Objects

### gui.impl.lobby.seniority_awards.seniority_reward_award_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AccountSettings", 
    "BlueprintScreenTooltips", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "LobbyNotificationWindow", 
    "R", 
    "SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP", 
    "SENIORITY_REWARD_SOUND_SPACE", 
    "SeniorityAwardsTooltip", 
    "SeniorityRewardAwardView", 
    "SeniorityRewardAwardViewModel", 
    "SeniorityRewardAwardWindow", 
    "ShopOnOpenState", 
    "TOOLTIPS_CONSTANTS", 
    "ViewImpl", 
    "ViewSettings", 
    "WDR_CURRENCY", 
    "WindowLayer", 
    "_AT_BADGE", 
    "_AT_NICKNAME_BADGE", 
    "_BONUSES_ORDER", 
    "_BT_BADGE", 
    "_BT_NICKNAME_BADGE", 
    "_EXCLUDED_BONUSES", 
    "_T50_2_STYLE_NAME", 
    "_keySortOrder", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "collectSeniorityAwardViewClass", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "getPlayerSeniorityAwardsUrl", 
    "getRewardCategoryForUI", 
    "getRewardTooltipContent", 
    "getSeniorityAwardsBonuses", 
    "getVehicleCD", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "showShop", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TOOLTIP_BLUEPRINT", 
    "TOOLTIP_BLUEPRINT_CONVERT_COUNT", 
    "TOOLTIP_BLUEPRINT_ITEM_PLACE", 
    "TOOLTIP_XP_DISCOUNT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.R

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

saReminderShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SENIORITY_REWARD_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SeniorityAwardsTooltip__seniorityAwardsCtrl", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, maxCategory, years)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_SeniorityRewardAwardView__getBackportTooltipData", 
    "_SeniorityRewardAwardView__itemsCache", 
    "_SeniorityRewardAwardView__lobbyContext", 
    "_SeniorityRewardAwardView__onOpenBtnClick", 
    "_SeniorityRewardAwardView__onSettingsChange", 
    "_SeniorityRewardAwardView__onShopBtnClick", 
    "_SeniorityRewardAwardView__seniorityAwardsCtrl", 
    "_SeniorityRewardAwardView__setBonuses", 
    "_SeniorityRewardAwardView__setSpecialCurrency", 
    "_SeniorityRewardAwardView__updateBonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getShopOnOpenState", 
    "_needBlockShopTransition", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCategory", 
    "getIsOtgRewardsAvailable", 
    "getMaxCategory", 
    "getShopOnOpenState", 
    "getShowWelcomeScreen", 
    "getSpecialCurrencyCount", 
    "getYears", 
    "onOpenBtnClick", 
    "onShopBtnClick", 
    "setBonuses", 
    "setCategory", 
    "setIsOtgRewardsAvailable", 
    "setMaxCategory", 
    "setShopOnOpenState", 
    "setShowWelcomeScreen", 
    "setSpecialCurrencyCount", 
    "setYears"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getMaxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShopOnOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShowWelcomeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getSpecialCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getYears

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setMaxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShopOnOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShowWelcomeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setSpecialCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setYears

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardWindow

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_AVAILABLE", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.WDR_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wdrcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.WindowLayer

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._keySortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.collectSeniorityAwardViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getPlayerSeniorityAwardsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getRewardCategoryForUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getRewardTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getSeniorityAwardsBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.isWelcomeScreenNeeded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.markWelcomeScreenShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

## Relationships

- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)