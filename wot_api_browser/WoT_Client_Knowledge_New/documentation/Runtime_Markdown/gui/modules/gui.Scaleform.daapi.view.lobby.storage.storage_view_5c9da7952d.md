# gui.Scaleform.daapi.view.lobby.storage.storage_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.storage_view
- **Objects:** 209
- **Updated:** 2026-12-02 11:02:08

## Objects

### gui.Scaleform.daapi.view.lobby.storage.storage_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "IStorageNovelty", 
    "LAST_STORAGE_VISITED_TIMESTAMP", 
    "LobbySubView", 
    "R", 
    "REQ_CRITERIA", 
    "STORAGE_CONSTANTS", 
    "STORAGE_SOUND_SPACE", 
    "StorageView", 
    "StorageViewMeta", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getCurrentTimestamp", 
    "getSectionsList", 
    "getStorageShellsData", 
    "showHangar", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.IStorageNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.LAST_STORAGE_VISITED_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastStorageVisitedTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.STORAGE_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_AUTO_TAB_SELECT_ENABLE", 
    "_COMMON_SOUND_SPACE", 
    "_StorageView__addHandlers", 
    "_StorageView__createSections", 
    "_StorageView__findActiveSectionAndTab", 
    "_StorageView__getItemsForSellEmpty", 
    "_StorageView__initialize", 
    "_StorageView__isSectionExist", 
    "_StorageView__itemsCache", 
    "_StorageView__lobbyContext", 
    "_StorageView__offersNovelty", 
    "_StorageView__offersProvider", 
    "_StorageView__onBlueprintsModeChanged", 
    "_StorageView__onInventoryUpdated", 
    "_StorageView__onOffersChanged", 
    "_StorageView__onOffersNoveltyUpdated", 
    "_StorageView__onServerSettingChanged", 
    "_StorageView__onStorageNoveltyUpdated", 
    "_StorageView__rebuildSections", 
    "_StorageView__removeHandlers", 
    "_StorageView__saveLastTimestamp", 
    "_StorageView__setActiveSectionIdx", 
    "_StorageView__setTabCounter", 
    "_StorageView__storageNovelty", 
    "_StorageView__switchSection", 
    "_StorageView__updateWindowForHiddenSection", 
    "_dispose", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "findActiveSectionAndTabId", 
    "navigateToHangar", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__addHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__createSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__findActiveSectionAndTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__getItemsForSellEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__isSectionExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onBlueprintsModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onInventoryUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onOffersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onOffersNoveltyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onStorageNoveltyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__rebuildSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__removeHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__saveLastTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__setActiveSectionIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__setTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__switchSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__updateWindowForHiddenSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hiddenSectionAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.findActiveSectionAndTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.navigateToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_selectSectionS", 
    "as_setButtonCounterS", 
    "as_setDataS", 
    "navigateToHangar", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_selectSectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_setButtonCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionIdx, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.navigateToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.getSectionsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.getStorageShellsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IStorageNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_setButtonCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.navigateToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageViewMeta.as_selectSectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__getItemsForSellEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__createSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onBlueprintsModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__isSectionExist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__rebuildSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onInventoryUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__saveLastTimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onOffersNoveltyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onStorageNoveltyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__removeHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__setTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__switchSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.findActiveSectionAndTabId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__findActiveSectionAndTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__onOffersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__setActiveSectionIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__addHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView._StorageView__updateWindowForHiddenSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.navigateToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_view.StorageView.onClose (Runtime class dictionary)