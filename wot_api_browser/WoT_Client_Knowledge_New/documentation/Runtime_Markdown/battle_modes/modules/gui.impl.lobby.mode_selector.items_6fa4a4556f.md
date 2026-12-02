# gui.impl.lobby.mode_selector.items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items
- **Objects:** 168
- **Updated:** 2026-12-02 11:12:39

## Objects

### gui.impl.lobby.mode_selector.items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BATTLE_PASS_SEASON_ID", 
    "BattlePassState", 
    "IBattlePassController", 
    "MODE_SELECTOR_BATTLE_PASS_SHOWN", 
    "PREBATTLE_ACTION_NAME", 
    "_arenaBonusTypeByModeName", 
    "base_item", 
    "dependency", 
    "epic_mode_selector_item", 
    "items_constants", 
    "mapbox_mode_selector_item", 
    "random_mode_selector_item", 
    "ranked_mode_selector_item", 
    "resetBattlePassStateForItem", 
    "saveBattlePassStateForItem", 
    "saveBattlePassStateForItems", 
    "setBattlePassState", 
    "spec_mode_selector_item", 
    "strongholds_mode_selector_item", 
    "trainings_mode_selector_item", 
    "typing", 
    "winback_mode_selector_item"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ARENA_BONUS_TYPE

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

### gui.impl.lobby.mode_selector.items.AccountSettings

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

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.BATTLE_PASS_SEASON_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

seasonId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.BattlePassState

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

### gui.impl.lobby.mode_selector.items.BattlePassState._member_type_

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
  "owner_class": "gui.impl.lobby.mode_selector.items.BattlePassState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.IBattlePassController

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

### gui.impl.lobby.mode_selector.items.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.MODE_SELECTOR_BATTLE_PASS_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

modeSelectorBattlePassShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.resetBattlePassStateForItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.saveBattlePassStateForItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeSelectorItem, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.saveBattlePassStateForItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.setBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.BattlePassState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.BattlePassState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.items_constants (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.base_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.spec_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.random_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items - **IMPORTS** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item (Runtime module namespace reference)