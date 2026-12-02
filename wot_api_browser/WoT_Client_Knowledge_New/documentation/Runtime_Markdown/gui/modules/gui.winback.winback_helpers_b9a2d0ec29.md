# gui.winback.winback_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.winback.winback_helpers
- **Objects:** 72
- **Updated:** 2026-12-02 11:18:07

## Objects

### gui.winback.winback_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/winback/winback_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "R", 
    "Winback", 
    "WinbackLeaveModeDialogView", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getQuestsFormatterBonusType", 
    "getWinbackSetting", 
    "leaveWinbackMode", 
    "selectRandom", 
    "setWinbackSetting"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.winback.winback_helpers.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.winback.winback_helpers.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.winback.winback_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.winback.winback_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.winback.winback_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.winback.winback_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.winback.winback_helpers.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.winback.winback_helpers.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.winback.winback_helpers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.winback.winback_helpers.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.winback.winback_helpers.WinbackLeaveModeDialogView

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
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.winback.winback_helpers.WinbackLeaveModeDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.winback.winback_helpers.WinbackLeaveModeDialogView"
}

### gui.winback.winback_helpers.WinbackLeaveModeDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.winback.winback_helpers.WinbackLeaveModeDialogView"
}

### gui.winback.winback_helpers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.winback.winback_helpers.getQuestsFormatterBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.winback.winback_helpers.getWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.winback.winback_helpers.leaveWinbackMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.winback.winback_helpers.selectRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.winback.winback_helpers.setWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.winback.winback_helpers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.winback.winback_helpers.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.winback.winback_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.winback.winback_helpers.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.winback.winback_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.winback.winback_helpers.AccountSettings - **DECLARES_METHOD** -> gui.winback.winback_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.winback.winback_helpers.WinbackLeaveModeDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.winback.winback_helpers.WinbackLeaveModeDialogView - **DECLARES_METHOD** -> gui.winback.winback_helpers.WinbackLeaveModeDialogView._getEvents (Runtime class dictionary)
- gui.winback.winback_helpers.WinbackLeaveModeDialogView - **DECLARES_PROPERTY** -> gui.winback.winback_helpers.WinbackLeaveModeDialogView.viewModel (Runtime property descriptor)
- gui.winback.winback_helpers.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)