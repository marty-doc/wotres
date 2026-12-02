# gui.IngameSoundNotifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.IngameSoundNotifications
- **Objects:** 124
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.IngameSoundNotifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/IngameSoundNotifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ComplexSoundNotifications", 
    "Event", 
    "IngameSoundNotifications", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_VO", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "SOUND", 
    "SoundGroups", 
    "TimeDeltaMeter", 
    "VSE", 
    "WWISE", 
    "_ENABLE_VO_LOGS", 
    "_SUBTITLES_END_MARKER", 
    "_SUBTITLE_PREFIX", 
    "absolute_import", 
    "importlib", 
    "isPlayerAvatar", 
    "namedtuple", 
    "partial", 
    "randrange", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.IngameSoundNotifications.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.IngameSoundNotifications.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.IngameSoundNotifications.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.ComplexSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "RTPC_EXT_SPG_SIGHT", 
    "SPG_DISTANT_THREAT_SOUND", 
    "_ComplexSoundNotifications__endSoundCallback", 
    "destroy", 
    "notifyEnemySPGShotSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.ComplexSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distToTarget, shooterPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "PlayingEvent", 
    "QueueItem", 
    "_IngameSoundNotifications__CIRCUMSTANCES_PATH", 
    "_IngameSoundNotifications__DEFAULT_LIFETIME", 
    "_IngameSoundNotifications__EVENTS_PATH", 
    "_IngameSoundNotifications__TICK_DELAY", 
    "_IngameSoundNotifications__checkLifetime", 
    "_IngameSoundNotifications__checkPause", 
    "_IngameSoundNotifications__importVSEContextClass", 
    "_IngameSoundNotifications__onTimeWarpStart", 
    "_IngameSoundNotifications__playDelayed", 
    "_IngameSoundNotifications__playFX", 
    "_IngameSoundNotifications__playFirstFromQueue", 
    "_IngameSoundNotifications__readConfigs", 
    "_IngameSoundNotifications__resetDelayedCallbacks", 
    "_IngameSoundNotifications__tick", 
    "_IngameSoundNotifications__tickGroup", 
    "_hideSubtitle", 
    "_showSubtitle", 
    "_soundMarkerHandler", 
    "clear", 
    "clearQueue", 
    "destroy", 
    "enableFX", 
    "enableVoices", 
    "getCircumstanceIndex", 
    "getCircumstanceInfo", 
    "getEventInfo", 
    "getFirstQueueEvent", 
    "getPlayingEventData", 
    "isCategoryEnabled", 
    "isPlaying", 
    "log", 
    "onNotificationBegins", 
    "play", 
    "playNextQueueEvent", 
    "replayLastQueueEvent", 
    "setCircumstanceGroupWeight", 
    "setCircumstanceWeight", 
    "setEventCooldown", 
    "setEventPriority", 
    "setRemapping", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.PlayingEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

PlayingEvent(eventName, vehicle, position, boundVehicle, is2D)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.QueueItem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

QueueItem(eventName, priority, time, vehicleID, checkFn, position, boundVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (contextPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (group, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subtitle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Battle Interface and HUD

### gui.IngameSoundNotifications.IngameSoundNotifications.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.enableFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, circGroup, circName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, circIndex, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, weight, hold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, circIndex, weight, hold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, priority, hold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, remap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.IngameSoundNotifications.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### gui.IngameSoundNotifications.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.LOG_VO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### gui.IngameSoundNotifications.SOUND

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.IngameSoundNotifications.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications._ENABLE_VO_LOGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications._SUBTITLES_END_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#end

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### gui.IngameSoundNotifications._SUBTITLE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.randrange

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.IngameSoundNotifications.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- gui.IngameSoundNotifications.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.IngameSoundNotifications.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.ComplexSoundNotifications - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.ComplexSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.ComplexSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.IngameSoundNotifications - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.IngameSoundNotifications.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer - **DECLARES_METHOD** -> gui.IngameSoundNotifications.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.TimeDeltaMeter - **DECLARES_METHOD** -> gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.IngameSoundNotifications - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.IngameSoundNotifications.IngameSoundNotifications - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.log (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.start (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.play (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.enableFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.QueueItem (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.PlayingEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.clear (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications - **DECLARES_METHOD** -> gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping (Runtime class dictionary)
- gui.IngameSoundNotifications - **IMPORTS** -> importlib (Runtime module namespace reference)
- gui.IngameSoundNotifications - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.IngameSoundNotifications - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.IngameSoundNotifications - **IMPORTS** -> VSE (Runtime module namespace reference)
- gui.IngameSoundNotifications.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._getValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.clearCache (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._readSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._readUserSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.rebindKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.convert (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings._setValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings - **DECLARES_METHOD** -> gui.IngameSoundNotifications.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.IngameSoundNotifications - **IMPORTS** -> Event (Runtime module namespace reference)