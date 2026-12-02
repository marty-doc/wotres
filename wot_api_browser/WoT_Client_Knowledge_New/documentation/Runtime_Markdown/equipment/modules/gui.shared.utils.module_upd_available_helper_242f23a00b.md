# gui.shared.utils.module_upd_available_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.module_upd_available_helper
- **Objects:** 92
- **Updated:** 2026-12-02 11:17:24

## Objects

### gui.shared.utils.module_upd_available_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/module_upd_available_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "_UnlockStats", 
    "_VehicleResearchInfo", 
    "_getNewCost", 
    "_getUnlockStats", 
    "_getVehicleResearchInfo", 
    "_isValidAccountType", 
    "_marksAsViewedAndSave", 
    "_validateAndGetVehicle", 
    "_validateVehicle", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getResearchInfo", 
    "getTypeOfCD", 
    "getVehicleResearchInfo", 
    "isOutOfWallet", 
    "namedtuple", 
    "typing", 
    "updateViewedItems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.AccountSettings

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

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.utils.module_upd_available_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.utils.module_upd_available_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.utils.module_upd_available_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.module_upd_available_helper.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache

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

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.module_upd_available_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.utils.module_upd_available_helper._UnlockStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.module_upd_available_helper.UnlockStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getNewViewedItems", 
    "getUnviewedItems", 
    "hasNewViewed", 
    "hasUnviewedItems", 
    "hasUnviewedVehicles", 
    "updateViewed"
  ], 
  "bases": [
    "gui.shared.utils.module_upd_available_helper.VehicleResearchInfo"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getNewViewedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getUnviewedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasNewViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.updateViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._getNewCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._getUnlockStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._getVehicleResearchInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper._isValidAccountType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._marksAsViewedAndSave

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, researchInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper._validateAndGetVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.utils.module_upd_available_helper._validateVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.utils.module_upd_available_helper.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.module_upd_available_helper.getResearchInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.module_upd_available_helper.getTypeOfCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.getVehicleResearchInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.utils.module_upd_available_helper.isOutOfWallet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.module_upd_available_helper.updateViewedItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **INHERITS** -> gui.shared.utils.module_upd_available_helper.VehicleResearchInfo (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.updateViewed (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasNewViewed (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getNewViewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getUnviewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedVehicles (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.module_upd_available_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.module_upd_available_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.module_upd_available_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.utils.module_upd_available_helper._UnlockStats - **INHERITS** -> gui.shared.utils.module_upd_available_helper.UnlockStats (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper._UnlockStats - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._UnlockStats.getVehXP (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._UnlockStats - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._UnlockStats - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper._UnlockStats.isUnlocked (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.module_upd_available_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.module_upd_available_helper.AccountSettings.setSessionSettings (Runtime class dictionary)