# story_mode.gui.scaleform.daapi.view.common.base_video

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.common.base_video
- **Objects:** 136
- **Updated:** 2026-12-02 11:23:01

## Objects

### story_mode.gui.scaleform.daapi.view.common.base_video

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/common/base_video.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BaseVideo", 
    "BigWorld", 
    "IStoryModeController", 
    "IntroVideoMeta", 
    "LOGGER_NAME", 
    "LogButtons", 
    "R", 
    "SOUND", 
    "SoundGroups", 
    "WWISE", 
    "Windowing", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_keyEventHandlers", 
    "g_playerEvents", 
    "getLogger", 
    "i18n", 
    "sendWWISEEventGlobal", 
    "typing"
  ]
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings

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

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_canVideoBePaused", 
    "_closeWindow", 
    "_disconnectHandler", 
    "_dispose", 
    "_getLoadingImage", 
    "_getLogger", 
    "_getSettings", 
    "_handleKeyEvent", 
    "_onWindowAccessibilityChanged", 
    "_populate", 
    "_soundMarkerHandler", 
    "_storyModeCtrl", 
    "onSkipButtonClicked", 
    "onSkipButtonVisible", 
    "onVideoComplete", 
    "onVideoStarted"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.meta.IntroVideoMeta.IntroVideoMeta"
  ]
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._canVideoBePaused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._disconnectHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getLoadingImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._soundMarkerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onSkipButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onSkipButtonVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onVideoStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_handleKeydownS", 
    "as_loadedS", 
    "as_pausePlaybackS", 
    "as_resumePlaybackS", 
    "as_setCurrentSubtitleS", 
    "as_setDataS", 
    "onSkipButtonClicked", 
    "onSkipButtonVisible", 
    "onVideoComplete", 
    "onVideoStarted"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_handleKeydownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_loadedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_pausePlaybackS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_resumePlaybackS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_setCurrentSubtitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onSkipButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onSkipButtonVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onVideoStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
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

### story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons"
}

### story_mode.gui.scaleform.daapi.view.common.base_video.R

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

### story_mode.gui.scaleform.daapi.view.common.base_video.SOUND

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

### story_mode.gui.scaleform.daapi.view.common.base_video._logger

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

### story_mode.gui.scaleform.daapi.view.common.base_video.g_playerEvents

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

### story_mode.gui.scaleform.daapi.view.common.base_video.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.common.base_video.sendWWISEEventGlobal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- story_mode.gui.scaleform.daapi.view.common.base_video.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **INHERITS** -> story_mode.gui.scaleform.daapi.view.meta.IntroVideoMeta.IntroVideoMeta (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getLoadingImage (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onVideoStarted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onVideoComplete (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._populate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._soundMarkerHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._dispose (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._disconnectHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._canVideoBePaused (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onSkipButtonVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._onWindowAccessibilityChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo.onSkipButtonClicked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getLogger (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._handleKeyEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._getSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.BaseVideo._closeWindow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.scaleform.daapi.view.common.base_video - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> Windowing (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_loadedS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_setCurrentSubtitleS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_resumePlaybackS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_handleKeydownS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onVideoStarted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onVideoComplete (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onSkipButtonVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_pausePlaybackS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.onSkipButtonClicked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.IntroVideoMeta.as_setDataS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNotifications (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilterDefault (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setManualData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNotificationDefault (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setUIFlag (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilterDefaults (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._getValue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.completeVersionedRules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setCounters (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFavorites (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearCache (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getCounters (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setNotifications (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._readSection (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getNewbieHints (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setNewbieHints (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._readUserSection (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.isCleanPC (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getBattleHints (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getUIFlag (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getFilter (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSessionSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.rebindKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.convert (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setFavorites (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getSettingsDefault (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setBattleHints (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setFilter (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getManualData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings._setValue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.onSettingsChanging (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearVersionedRules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.common.base_video.AccountSettings.setSessionSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.common.base_video - **IMPORTS** -> BigWorld (Runtime module namespace reference)