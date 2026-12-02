# account_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers
- **Objects:** 71
- **Updated:** 2026-12-02 10:57:12

## Objects

### account_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "AccountSettings", 
    "AccountSyncData", 
    "BattleResultsCache", 
    "BigWorld", 
    "ClientBattleRoyale", 
    "ClientGoodies", 
    "ClientInvitations", 
    "CrewAccountController", 
    "CustomFilesCache", 
    "DossierCache", 
    "Inventory", 
    "QuestProgress", 
    "Shop", 
    "Stats", 
    "SyncController", 
    "abilities", 
    "absolute_import", 
    "account_validator", 
    "achievements20", 
    "battle_pass", 
    "challenges", 
    "client_anonymizer", 
    "client_badges", 
    "client_blueprints", 
    "client_epic_meta_game", 
    "client_ranked", 
    "client_recycle_bin", 
    "convertGold", 
    "counter_settings", 
    "datetime", 
    "dog_tags", 
    "festivity_manager", 
    "game_restrictions", 
    "gameplay_ctx", 
    "getAccountDatabaseID", 
    "getAccountHelpersConfig", 
    "getPlayerID", 
    "getPremiumExpiryDelta", 
    "gift_system", 
    "isClanEnabled", 
    "isDemonstrator", 
    "isDemonstratorExpert", 
    "isLongDisconnectedFromCenter", 
    "isMoneyTransfer", 
    "isOutOfWallet", 
    "isRoamingEnabled", 
    "maps_training", 
    "offers", 
    "optional_devices_assistant_config", 
    "persistent_caches", 
    "pet_system", 
    "premium_info", 
    "rare_achievements", 
    "session_statistics", 
    "settings_core", 
    "spa_flags", 
    "telecom_rentals", 
    "tokens", 
    "trade_in", 
    "vehicle_rotation", 
    "winback"
  ]
}

### account_helpers.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### account_helpers.AccountSettings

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### account_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.convertGold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gold)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.getAccountHelpersConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### account_helpers.getPlayerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.getPremiumExpiryDelta

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expiryTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.isClanEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### account_helpers.isDemonstrator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.isDemonstratorExpert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.isLongDisconnectedFromCenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.isMoneyTransfer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.isOutOfWallet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.isRoamingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers - **IMPORTS** -> account_helpers.festivity_manager (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.abilities (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.Stats (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_anonymizer (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.optional_devices_assistant_config (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.pet_system (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.QuestProgress (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.ClientBattleRoyale (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.challenges (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.dog_tags (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.Inventory (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_epic_meta_game (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_ranked (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.counter_settings (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.game_restrictions (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.achievements20 (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.CrewAccountController (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.settings_core (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.CustomFilesCache (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.offers (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.spa_flags (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.winback (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_blueprints (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.account_validator (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.gameplay_ctx (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.DossierCache (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> shared_utils.account_helpers.BattleResultsCache (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> shared_utils.account_helpers.ClientInvitations (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.battle_pass (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.tokens (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.rare_achievements (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.SyncController (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.persistent_caches (Runtime module namespace reference)
- account_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setManualData (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._getValue (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setCounters (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.clearCache (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getCounters (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._readSection (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getFilter (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.convert (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setFilter (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getManualData (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings._setValue (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings - **DECLARES_METHOD** -> account_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- account_helpers - **IMPORTS** -> account_helpers.trade_in (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> datetime (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.gift_system (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.Shop (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.session_statistics (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.premium_info (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.maps_training (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.vehicle_rotation (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_recycle_bin (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.telecom_rentals (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.ClientGoodies (Runtime module namespace reference)
- account_helpers - **IMPORTS** -> account_helpers.client_badges (Runtime module namespace reference)