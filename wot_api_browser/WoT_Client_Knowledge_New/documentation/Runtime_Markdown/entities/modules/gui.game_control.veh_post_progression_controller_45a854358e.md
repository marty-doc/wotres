# gui.game_control.veh_post_progression_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.veh_post_progression_controller
- **Objects:** 216
- **Updated:** 2026-12-02 11:05:33

## Objects

### gui.game_control.veh_post_progression_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/veh_post_progression_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "FEATURE_BY_GROUP_ID", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IVehiclePostProgressionController", 
    "REQ_CRITERIA", 
    "SERVER_SETTINGS_KEY", 
    "SUPPORT_EXT_DATA_FEATURES", 
    "VehiclePostProgressionConfig", 
    "VehiclePostProgressionController", 
    "VehiclesPostProgression", 
    "_INVENTORY_KEYS", 
    "_INVENTORY_ROOT", 
    "_SETTIGS_ROOT", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getDiffID", 
    "makeTupleByDict", 
    "map", 
    "showWelcomeUnlockMsg", 
    "typing", 
    "vehicles", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.veh_post_progression_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.veh_post_progression_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.veh_post_progression_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.veh_post_progression_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.veh_post_progression_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.game_control.veh_post_progression_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.SERVER_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle_post_progression_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.SUPPORT_EXT_DATA_FEATURES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehiclePostProgressionFeatures

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaults", 
    "isEnabled", 
    "isRoleSlotEnabled", 
    "isSetupSwitchEnabled", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._VehiclePostProgression"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isRoleSlotEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isSetupSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehiclePostProgressionController__getInvalidBySettings", 
    "_VehiclePostProgressionController__getPostProgressionSettings", 
    "_VehiclePostProgressionController__itemsCache", 
    "_VehiclePostProgressionController__lobbyContext", 
    "_VehiclePostProgressionController__onProgressionSettingsUpdate", 
    "_VehiclePostProgressionController__onServerSettingsChanged", 
    "_VehiclePostProgressionController__settingsCore", 
    "_VehiclePostProgressionController__tryShowWelcomeUnlockMsg", 
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IVehiclePostProgressionController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__getInvalidBySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsDiff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__getPostProgressionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__onProgressionSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__tryShowWelcomeUnlockMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclePostProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ROOT_KEY", 
    "_VehiclesPostProgression__data", 
    "_VehiclesPostProgression__dataW", 
    "_storage", 
    "_storageW", 
    "clean", 
    "getDefaultStorage", 
    "getVehicleFeaturesList", 
    "getVehicleState", 
    "removeVehicleState", 
    "setVehicleState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression._storage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression._storageW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.clean

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getDefaultStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getVehicleFeaturesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.removeVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller.VehiclesPostProgression.setVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD, vehicleState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.veh_post_progression_controller._INVENTORY_ROOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

inventory

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller._SETTIGS_ROOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

serverSettings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.getDiffID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemdID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Progression and Economy

### gui.game_control.veh_post_progression_controller.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.veh_post_progression_controller.map"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Progression and Economy

### gui.game_control.veh_post_progression_controller.showWelcomeUnlockMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.veh_post_progression_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

## Relationships

- gui.game_control.veh_post_progression_controller.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.map - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.map.next (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **INHERITS** -> helpers.server_settings._VehiclePostProgression (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isRoleSlotEnabled (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isEnabled (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.replace (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.defaults (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionConfig.isSetupSwitchEnabled (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IVehiclePostProgressionController (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__getPostProgressionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__onProgressionSettingsUpdate (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onLobbyInited (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__tryShowWelcomeUnlockMsg (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclePostProgressionController._VehiclePostProgressionController__getInvalidBySettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.setVehicleState (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.removeVehicleState (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getVehicleFeaturesList (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression._storageW (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression._storage (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.clean (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getVehicleState (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.VehiclesPostProgression - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.VehiclesPostProgression.getDefaultStorage (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.veh_post_progression_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.veh_post_progression_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.game_control.veh_post_progression_controller.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)