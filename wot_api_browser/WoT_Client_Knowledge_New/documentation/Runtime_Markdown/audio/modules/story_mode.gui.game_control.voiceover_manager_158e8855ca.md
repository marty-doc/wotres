# story_mode.gui.game_control.voiceover_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/story_mode.gui.game_control.voiceover_manager
- **Objects:** 86
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.game_control.voiceover_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "Event", 
    "IS_DEVELOPMENT", 
    "IVoiceoverManager", 
    "SOUND", 
    "SoundGroups", 
    "VoiceoverManager", 
    "WWISE", 
    "_UPDATE_PERIOD", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "i18n", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.voiceover_manager.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.voiceover_manager.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Controls and Input

### story_mode.gui.game_control.voiceover_manager.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.game_control.voiceover_manager.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.voiceover_manager.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.Event"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.voiceover_manager.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "currentCtx", 
    "currentSubtitle", 
    "isPlaying", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentSubtitle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.playVoiceover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.stopVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_callbackId", 
    "_currentCtx", 
    "_currentSound", 
    "_currentSubtitle", 
    "_delay", 
    "_onAvatarBecomeNonPlayer", 
    "_onEndCallbackId", 
    "_onEndEvent", 
    "_soundMarkerHandler", 
    "_update", 
    "currentCtx", 
    "currentSubtitle", 
    "fini", 
    "init", 
    "isPlaying", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onStarted", 
    "onStopped", 
    "onSubtitleHide", 
    "onSubtitleShow", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onEndEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onEnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._soundMarkerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentSubtitle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.playVoiceover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.stopVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager._UPDATE_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.voiceover_manager.g_playerEvents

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.voiceover_manager.partial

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.game_control.voiceover_manager.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotifications (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualData (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotificationDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setUIFlag (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefaults (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._getValue (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.completeVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setCounters (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getFavorites (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.clearCache (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getCounters (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setNotifications (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._readSection (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getNewbieHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setNewbieHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._readUserSection (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.isCleanPC (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getUIFlag (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.rebindKey (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.convert (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setFavorites (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettingsDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setFilter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualData (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings._setValue (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.onSettingsChanging (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.AccountSettings.setSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **INHERITS** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager._update (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.fini (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager._soundMarkerHandler (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onEndEvent (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.init (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onAvatarBecomeNonPlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.game_control.voiceover_manager.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.Event - **DECLARES_METHOD** -> story_mode.gui.game_control.voiceover_manager.Event.clear (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)