# comp7_core.gui.battle_control.controllers.comp7_voip_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7_core.gui.battle_control.controllers.comp7_voip_ctrl
- **Objects:** 140
- **Updated:** 2026-12-02 10:58:31

## Objects

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "AccountSettings", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COMP7_IS_VOIP_IN_BATTLE_ACTIVATED", 
    "ClientActionMessage", 
    "CommandMapping", 
    "Comp7VOIPController", 
    "IBattleSessionProvider", 
    "IComp7VOIPController", 
    "IS_CHINA", 
    "Keys", 
    "R", 
    "REQUEST_COOLDOWN", 
    "SoundGroups", 
    "VOIP", 
    "_VOICE_CHAT_ENTER_SOUND_EVENT", 
    "_VOICE_CHAT_EXIT_SOUND_EVENT", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_keyEventHandlers", 
    "g_messengerEvents", 
    "getKey", 
    "getReadableKey", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.COMP7_IS_VOIP_IN_BATTLE_ACTIVATED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7IsVoipInBattleActivated

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_Comp7VOIPController__VOIPManager", 
    "_Comp7VOIPController__arenaBonusType", 
    "_Comp7VOIPController__clearCooldown", 
    "_Comp7VOIPController__cooldownCallback", 
    "_Comp7VOIPController__getMessage", 
    "_Comp7VOIPController__handleKeyEvent", 
    "_Comp7VOIPController__isSoloPlayer", 
    "_Comp7VOIPController__isTeamChannelAvailable", 
    "_Comp7VOIPController__messageShown", 
    "_Comp7VOIPController__onChannelAvailable", 
    "_Comp7VOIPController__restoreChannelState", 
    "_Comp7VOIPController__sessionProvider", 
    "_Comp7VOIPController__subscribe", 
    "_Comp7VOIPController__tryActivateVOIP", 
    "_Comp7VOIPController__tryShowInfoMessage", 
    "_Comp7VOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__VOIPManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__arenaBonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__clearCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__isSoloPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__restoreChannelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._VOICE_CHAT_ENTER_SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp_7_voicechat_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._VOICE_CHAT_EXIT_SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp_7_voicechat_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.getKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **INHERITS** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__isSoloPlayer (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__arenaBonusType (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__onChannelAvailable (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.arenaLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__VOIPManager (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__getMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__handleKeyEvent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__clearCooldown (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__restoreChannelState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> VOIP (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> Keys (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._getValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setCounters (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearCache (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCounters (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readSection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.convert (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFilter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._setValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)