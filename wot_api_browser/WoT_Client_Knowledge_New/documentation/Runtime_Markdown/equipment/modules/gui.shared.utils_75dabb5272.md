# gui.shared.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils
- **Objects:** 239
- **Updated:** 2026-12-02 11:17:21

## Objects

### gui.shared.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 169, 
  "attribute_names": [
    "AIMING_TIME_PROP_NAME", 
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "AVG_DAMAGE_PER_SECOND", 
    "AccountCommands", 
    "AccountSettings", 
    "BURST_COUNT", 
    "BURST_FIRE_RATE", 
    "BURST_SIZE", 
    "BURST_TIME_INTERVAL", 
    "BigWorld", 
    "CHASSIS_REPAIR_TIME", 
    "CHASSIS_REPAIR_TIME_YOH", 
    "CLIP_VEHICLES_CD_PROP_NAME", 
    "CLIP_VEHICLES_PROP_NAME", 
    "CONTINUOUS_DAMAGE_PER_SECOND", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "CRITICAL_HIT_CHANCE", 
    "DAMAGE_PROP_NAME", 
    "DISPERSION_RADIUS", 
    "DISPERSION_RADIUS_PROP_NAME", 
    "DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "EXTRA_MODULE_INFO", 
    "FIELD_HIGHLIGHT_TYPE", 
    "FIELD_SPECIALIZATIONS", 
    "GUARANTEED_STUN_DURATION_PROP_NAME", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_LOW_CHARGE_SHOT", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_NORMAL", 
    "GUN_TWIN_GUN", 
    "HangarSpace", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LOW_CHARGE_SHOT", 
    "ListPaginator", 
    "MAX_MUTABLE_DAMAGE_PROP_NAME", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MIN_MUTABLE_DAMAGE_PROP_NAME", 
    "MethodsRules", 
    "NORMALIZATION_ANGLE", 
    "PENETRATION_LOSS", 
    "PIERCING_POWER_PROP_NAME", 
    "R", 
    "RELOAD_MAGAZINE_TIME_PROP_NAME", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "RICOCHET_ANGLE", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "RareAchievementsCache", 
    "SHELLS_COUNT_PROP_NAME", 
    "SHELLS_PROP_NAME", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "STUN_DURATION_PROP_NAME", 
    "SelectorBattleTypesUtils", 
    "SettingRecord", 
    "SettingRootRecord", 
    "Settings", 
    "SortKey", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_OFF_TIME", 
    "TURBOSHAFT_SWITCH_ON_TIME", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_RELOAD_ONE_GUN_TIME", 
    "TWIN_GUN_RELOAD_TIME", 
    "TWIN_GUN_RELOAD_TWO_GUN_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "TimeInterval", 
    "UNICHARGED_VEHICLES_PROP_NAME", 
    "VEHICLES_PROP_NAME", 
    "ValidationResult", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "WHEELED_SWITCH_TIME", 
    "_FLASH_OBJECT_SYS_ATTRS", 
    "_REPLACEMENTS", 
    "_ROMAN_FORBIDDEN_LANGUAGES", 
    "_STR_CASING_OPTIONS", 
    "_SortKeyByFields", 
    "absolute_import", 
    "avg", 
    "backoff", 
    "backport", 
    "callable_delayer", 
    "changeStringCasing", 
    "class_for_name", 
    "cmp", 
    "code2str", 
    "constants", 
    "copyToClipboard", 
    "decorators", 
    "division", 
    "filter", 
    "flashObject2Dict", 
    "functions", 
    "getAccountDatabaseID", 
    "getAvatarDatabaseID", 
    "getImageSize", 
    "getLanguageCode", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "graphics", 
    "hangar_space_reloader", 
    "imghdr", 
    "inspect", 
    "isPopupsWindowsOpenDisabled", 
    "isRomanNumberForbidden", 
    "isVehicleObserver", 
    "key_mapping", 
    "listeners_collection", 
    "makeSearchableString", 
    "mapTextureToTheMemory", 
    "module_upd_available_helper", 
    "monitor_settings", 
    "namedtuple", 
    "plugins", 
    "range", 
    "removeTextureFromMemory", 
    "requesters", 
    "role_presenter_helper", 
    "roundByModulo", 
    "scheduled_notifications", 
    "showAFKWarningInWindowsBar", 
    "showInvitationInWindowsBar", 
    "skill_presenter_helper", 
    "sortByFields", 
    "struct", 
    "sys", 
    "tankmen_stats_cache", 
    "toLower", 
    "toUpper", 
    "transport", 
    "unicode", 
    "uuid", 
    "vehicle_collector_helper", 
    "vehs_core", 
    "viewitems", 
    "weightedAvg", 
    "zip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.AIMING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

aimingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.utils.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.AVG_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

avgDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.utils.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.utils.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.utils.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.BURST_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.BURST_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstSize

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.BURST_TIME_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstTimeInterval

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.utils.CHASSIS_REPAIR_TIME_YOH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTimeYoh

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.utils.CLIP_VEHICLES_CD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

clipVehiclesCD

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.CLIP_VEHICLES_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

clipVehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.CONTINUOUS_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.CRITICAL_HIT_CHANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

criticalHitChance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

damage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.DISPERSION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispertionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.utils.DISPERSION_RADIUS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispersionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.utils.DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyAfterShotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.utils.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.utils.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.EXTRA_MODULE_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extraModuleInfo

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.FIELD_HIGHLIGHT_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

highlightType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.FIELD_SPECIALIZATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

specs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUARANTEED_STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteedStunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CAN_BE_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_NORMAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.GUN_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.utils.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.utils.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.utils.LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

14

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.utils.MAX_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.MAX_STEERING_LOCK_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxSteeringLockAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.MIN_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

minMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.NORMALIZATION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normalizationAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.utils.PENETRATION_LOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

penetrationLoss

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.utils.PIERCING_POWER_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piercingPower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.utils.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.utils.RELOAD_MAGAZINE_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadMagazineTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.RICOCHET_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ricochetAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.utils.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.utils.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationReuseAndDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.utils.ROCKET_ACCELERATION_SPEED_LIMITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationSpeedLimits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.utils.SHELLS_COUNT_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellsCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.utils.SHELLS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shells

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.utils.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.utils.SHELL_RELOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellReloadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.utils.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.utils.STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SettingRecord"
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRootRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSettingName", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.shared.utils.SettingRecord"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRootRecord._getSettingName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SettingRootRecord"
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRootRecord.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SettingRootRecord"
}

**Additional Topics:** User Interface

### gui.shared.utils.SettingRootRecord.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SettingRootRecord"
}

**Additional Topics:** User Interface

### gui.shared.utils.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SortKey"
}

**Additional Topics:** User Interface

### gui.shared.utils.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureAvgDamagePerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.utils.TEMPERATURE_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.utils.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.utils.TURBOSHAFT_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.utils.TURBOSHAFT_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TURBOSHAFT_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TWIN_GUN_RELOAD_ONE_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSingleGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TWIN_GUN_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TWIN_GUN_RELOAD_TWO_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeTwinGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunSwitchFireModeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.utils.TWIN_GUN_TOP_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunTopSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.utils.UNICHARGED_VEHICLES_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

uniChargedVehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.VEHICLES_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, reason)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isValid", 
    "reason"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.ValidationResult.reason

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.utils.WHEELED_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.utils.WHEELED_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.WHEELED_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils.WHEELED_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.utils._SortKeyByFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_cmp", 
    "fields", 
    "item", 
    "valueGetter"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils._SortKeyByFields._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils._SortKeyByFields"
}

**Additional Topics:** User Interface

### gui.shared.utils.avg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (devidend, devider)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.changeStringCasing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string, isUpper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.class_for_name

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module_name, class_name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.copyToClipboard

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.filter"
}

**Additional Topics:** User Interface

### gui.shared.utils.flashObject2Dict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.getAvatarDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.utils.getImageSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imageData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.isPopupsWindowsOpenDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.utils.isRomanNumberForbidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.isVehicleObserver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.shared.utils.makeSearchableString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inputString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.mapTextureToTheMemory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.range"
}

**Additional Topics:** User Interface

### gui.shared.utils.removeTextureFromMemory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (textureID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.utils.roundByModulo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, rate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.showAFKWarningInWindowsBar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.utils.showInvitationInWindowsBar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.utils.sortByFields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.toLower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** Localization and Text, User Interface

### gui.shared.utils.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.weightedAvg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.zip"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.utils - **IMPORTS** -> gui.shared.utils.key_mapping (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.backoff (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.RareAchievementsCache (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.graphics (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> struct (Runtime module namespace reference)
- gui.shared.utils.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.zip - **DECLARES_METHOD** -> gui.shared.utils.zip.next (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.skill_presenter_helper (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.module_upd_available_helper (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.SettingRootRecord - **INHERITS** -> gui.shared.utils.SettingRecord (Runtime class __bases__)
- gui.shared.utils.SettingRootRecord - **DECLARES_METHOD** -> gui.shared.utils.SettingRootRecord.load (Runtime class dictionary)
- gui.shared.utils.SettingRootRecord - **DECLARES_METHOD** -> gui.shared.utils.SettingRootRecord.save (Runtime class dictionary)
- gui.shared.utils.SettingRootRecord - **DECLARES_METHOD** -> gui.shared.utils.SettingRootRecord._getSettingName (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.hangar_space_reloader (Runtime module namespace reference)
- gui.shared.utils.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.SortKey - **DECLARES_METHOD** -> gui.shared.utils.SortKey._cmp (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.role_presenter_helper (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.vehicle_collector_helper (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.requesters (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> uuid (Runtime module namespace reference)
- gui.shared.utils._SortKeyByFields - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.shared.utils._SortKeyByFields - **DECLARES_METHOD** -> gui.shared.utils._SortKeyByFields._cmp (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.TimeInterval (Runtime module namespace reference)
- gui.shared.utils.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.upper (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isnumeric (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.startswith (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.lstrip (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rpartition (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.replace (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isdigit (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.endswith (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.splitlines (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.expandtabs (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.strip (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.ljust (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isdecimal (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rjust (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isalnum (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rindex (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.capitalize (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.format (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.find (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.decode (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isalpha (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.split (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rstrip (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode._formatter_parser (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.translate (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.istitle (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.index (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.swapcase (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.islower (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.zfill (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rsplit (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.encode (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.count (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.lower (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.join (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.center (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.partition (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.rfind (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isspace (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode._formatter_field_name_split (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.title (Runtime class dictionary)
- gui.shared.utils.unicode - **DECLARES_METHOD** -> gui.shared.utils.unicode.isupper (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.utils.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.ValidationResult - **DECLARES_METHOD** -> gui.shared.utils.ValidationResult._make (Runtime class dictionary)
- gui.shared.utils.ValidationResult - **DECLARES_PROPERTY** -> gui.shared.utils.ValidationResult.isValid (Runtime property descriptor)
- gui.shared.utils.ValidationResult - **DECLARES_PROPERTY** -> gui.shared.utils.ValidationResult.reason (Runtime property descriptor)
- gui.shared.utils.ValidationResult - **DECLARES_METHOD** -> gui.shared.utils.ValidationResult._replace (Runtime class dictionary)
- gui.shared.utils.ValidationResult - **DECLARES_METHOD** -> gui.shared.utils.ValidationResult._asdict (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.plugins (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.ListPaginator (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.listeners_collection (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.transport (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.utils.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.range - **DECLARES_METHOD** -> gui.shared.utils.range.count (Runtime class dictionary)
- gui.shared.utils.range - **DECLARES_METHOD** -> gui.shared.utils.range.index (Runtime class dictionary)
- gui.shared.utils.range - **DECLARES_PROPERTY** -> gui.shared.utils.range.stop (Runtime property descriptor)
- gui.shared.utils.range - **DECLARES_PROPERTY** -> gui.shared.utils.range.start (Runtime property descriptor)
- gui.shared.utils.range - **DECLARES_PROPERTY** -> gui.shared.utils.range.step (Runtime property descriptor)
- gui.shared.utils.range - **DECLARES_METHOD** -> gui.shared.utils.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.MethodsRules (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.callable_delayer (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.tankmen_stats_cache (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.monitor_settings (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.scheduled_notifications (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> gui.shared.utils.HangarSpace (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.shared.utils - **IMPORTS** -> imghdr (Runtime module namespace reference)
- gui.shared.utils.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.filter - **DECLARES_METHOD** -> gui.shared.utils.filter.next (Runtime class dictionary)
- gui.shared.utils.SettingRecord - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.SettingRecord - **DECLARES_METHOD** -> gui.shared.utils.SettingRecord._asdict (Runtime class dictionary)