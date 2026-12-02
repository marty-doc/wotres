# last_stand.gui.impl.lobby.mode_selector.ls_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.mode_selector.ls_selector_item
- **Objects:** 219
- **Updated:** 2026-12-02 11:20:56

## Objects

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "BATTLE_PASS_SEASON_ID", 
    "BattlePassState", 
    "GUI_SETTINGS", 
    "IBattlePassController", 
    "ILSController", 
    "LSSelectorItem", 
    "LS_INFO_PAGE_KEY", 
    "MODE_SELECTOR_BATTLE_PASS_SHOWN", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "PERFORMANCE_MAP", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getFormattedTimeLeft", 
    "getSettings", 
    "resetBattlePassStateForItem", 
    "showBrowserOverlayView", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings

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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BATTLE_PASS_SEASON_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

seasonId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NEW", 
    "NONE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState._member_type_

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
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.GUI_SETTINGS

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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_LSSelectorItem__getEndDate", 
    "_LSSelectorItem__onEventUpdate", 
    "_LSSelectorItem__setBattlePassState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "bpController", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__onEventUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__setBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemVM)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.calendarTooltipText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LS_INFO_PAGE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPageLastStand

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.MODE_SELECTOR_BATTLE_PASS_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

modeSelectorBattlePassShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceGroup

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.R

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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LAST_STAND_BATTLE_PAGE", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.WindowLayer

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

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.resetBattlePassStateForItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.activateChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getStylesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardLogic (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeAllRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPaused (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRareLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isFinalLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSingleAward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isValidBattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isHoliday (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isExtraChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.onSettingsChanging (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS._const_type (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.calendarTooltipText (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._isInfoIconVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleInfoPageClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__getEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onDisposing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__setBattlePassState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.isSelectable (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onInitializing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__onEventUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)