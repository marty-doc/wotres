# gui.Scaleform.daapi.view.common.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.shared
- **Objects:** 108
- **Updated:** 2026-12-02 11:00:57

## Objects

### gui.Scaleform.daapi.view.common.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "FILTER_KEYS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "VEHICLE_CAROUSEL_COUNTERS_SEEN", 
    "_CAN_BE_MARKED_AS_SEEN_VEHICLE_FILTERS", 
    "absolute_import", 
    "dependency", 
    "isVehicleFilterNew", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings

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

### gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.common.shared.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.common.shared.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.AccountSettings"
}

### gui.Scaleform.daapi.view.common.shared.FILTER_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.shared.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.common.shared.IItemsCache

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

### gui.Scaleform.daapi.view.common.shared.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.shared.VEHICLE_CAROUSEL_COUNTERS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleCarouselCountersSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.shared.isVehicleFilterNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.shared.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.shared.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.shared - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.shared.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.shared.AccountSettings.setSessionSettings (Runtime class dictionary)