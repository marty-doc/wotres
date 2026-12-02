# gui.impl.lobby.crystals_promo.crystals_promo_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crystals_promo.crystals_promo_view
- **Objects:** 200
- **Updated:** 2026-12-02 11:11:40

## Objects

### gui.impl.lobby.crystals_promo.crystals_promo_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BattleTypeModel", 
    "BattleTypesEnum", 
    "CRYSTALS_INFO_SHOWN", 
    "ConditionModel", 
    "CrystalsPromoView", 
    "CrystalsPromoViewModel", 
    "IAppLoader", 
    "ILobbyContext", 
    "IS_CHINA", 
    "Origin", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_DEFAULT_EQUIPMENT_PRICE", 
    "_DEFAULT_INSTRUCTION_PRICE", 
    "_DEFAULT_LEVEL", 
    "_DEFAULT_VEHICLE_DESCR", 
    "_DEFAULT_VEHICLE_PRICE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getBonsDevicesUrl", 
    "getBonsInstructionsUrl", 
    "getBonsVehiclesUrl", 
    "getIntegralFormat", 
    "logging", 
    "server_settings", 
    "showIngameShop", 
    "switchHangarOverlaySoundFilter"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ARENA_BONUS_TYPE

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "conditions", 
    "getBonusBattleType", 
    "getConditionsType", 
    "getTitle", 
    "setBonusBattleType", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getBonusBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getConditionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setBonusBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LEVELS", 
    "VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CRYSTALS_INFO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crystalsInfoShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getForDefeat", 
    "getForWin", 
    "getPosition", 
    "setForDefeat", 
    "setForWin", 
    "setPosition"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForDefeat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForDefeat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CrystalsPromoView__appLoader", 
    "_CrystalsPromoView__createConditionModel", 
    "_CrystalsPromoView__fillBattleItemModel", 
    "_CrystalsPromoView__fillBattleTypesByVehicle", 
    "_CrystalsPromoView__goToShopHandler", 
    "_CrystalsPromoView__lobbyContext", 
    "_CrystalsPromoView__onServerSettingsChanged", 
    "_CrystalsPromoView__updateCondition", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__createConditionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (position, win, defeat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleTypes, levelInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__goToShopHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__updateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "EQUIPMENT_TAB", 
    "INSTRUCTIONS_TAB", 
    "TANKS_TAB", 
    "_initialize", 
    "getBattleTypesByVehicle", 
    "getBattleTypesByVehicleType", 
    "getEquipmentPrice", 
    "getInstructionPrice", 
    "getIsChina", 
    "getSelectedTab", 
    "getSyncInitiator", 
    "getVehiclePrice", 
    "goToShop", 
    "setBattleTypesByVehicle", 
    "setEquipmentPrice", 
    "setInstructionPrice", 
    "setIsChina", 
    "setSelectedTab", 
    "setSyncInitiator", 
    "setVehiclePrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getEquipmentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getInstructionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getIsChina

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setBattleTypesByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setEquipmentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setInstructionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setIsChina

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.Origin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "HANGAR_BONS_SCREEN", 
    "HANGAR_TOP_MENU", 
    "HERO_TANK", 
    "STORAGE", 
    "WITHOUT_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.R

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_EQUIPMENT_PRICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_INSTRUCTION_PRICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_VEHICLE_DESCR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

65617

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_VEHICLE_PRICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.crystals_promo.crystals_promo_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsDevicesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsInstructionsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.crystals_promo.crystals_promo_view.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crystals_promo.crystals_promo_view.showIngameShop

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Store and Purchases

### gui.impl.lobby.crystals_promo.crystals_promo_view.switchHangarOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__updateCondition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__goToShopHandler (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__createConditionModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.Origin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getEquipmentPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSelectedTab (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setEquipmentPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSelectedTab (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setInstructionPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getIsChina (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getInstructionPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setIsChina (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.crystals_promo.crystals_promo_view - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getConditionsType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setBonusBattleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getBonusBattleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.conditions (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.crystals_promo_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForWin (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForDefeat (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getPosition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForWin (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForDefeat (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setPosition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)