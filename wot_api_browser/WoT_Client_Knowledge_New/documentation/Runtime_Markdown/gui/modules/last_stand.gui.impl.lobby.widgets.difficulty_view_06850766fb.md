# last_stand.gui.impl.lobby.widgets.difficulty_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.widgets.difficulty_view
- **Objects:** 291
- **Updated:** 2026-12-02 11:21:08

## Objects

### last_stand.gui.impl.lobby.widgets.difficulty_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DifficultyItemModel", 
    "DifficultyLevel", 
    "DifficultyTooltipView", 
    "DifficultyView", 
    "DifficultyViewModel", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "IPlatoonController", 
    "IUnitListener", 
    "LastStandSquadEntity", 
    "R", 
    "StateEnum", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getFormattedMissionsList", 
    "prbEntityProperty"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings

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

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettingsKeys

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

### last_stand.gui.impl.lobby.widgets.difficulty_view.DEFAULT_DIFFICULTY_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissions", 
    "getIsLocked", 
    "getIsNew", 
    "getLevel", 
    "getMissionCount", 
    "getModifier", 
    "getState", 
    "setCompletedMissions", 
    "setIsLocked", 
    "setIsNew", 
    "setLevel", 
    "setMissionCount", 
    "setModifier", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getMissionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setMissionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel._member_type_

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
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_DifficultyView__fillViewModel", 
    "_DifficultyView__onSwitchLevel", 
    "_DifficultyView__onUpdateDifficultyLevelsViewState", 
    "_DifficultyView__select", 
    "_DifficultyView__selectLevel", 
    "_DifficultyView__updateLevelStatus", 
    "_DifficultyView__updateMissionsStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_difficultyCtrl", 
    "_onLoading", 
    "_platoonCtrl", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "onPrbEntitySwitched", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "prbEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onSwitchLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateLevelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateMissionsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDifficulties", 
    "getDifficultiesType", 
    "getIsDisabled", 
    "getIsSearchingPlatoon", 
    "onSwitchLevel", 
    "setDifficulties", 
    "setIsDisabled", 
    "setIsSearchingPlatoon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficulties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficultiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsSearchingPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setDifficulties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsSearchingPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController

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

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.addArenaIDToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isArenaIDInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.missionsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

**Additional Topics:** Entities and Components

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

**Additional Topics:** Entities and Components

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onLevelsInfoReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accoundDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.R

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent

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

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.getFormattedMissionsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionsIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Relationships

- last_stand.gui.impl.lobby.widgets.difficulty_view.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficultiesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsSearchingPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setDifficulties (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficulties (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsSearchingPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__select (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateMissionsStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onSwitchLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getQueueType (Runtime class dictionary)