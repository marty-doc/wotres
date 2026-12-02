# gui.server_events.personal_missions_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/gui.server_events.personal_missions_cache
- **Objects:** 307
- **Updated:** 2026-12-02 11:16:18

## Objects

### gui.server_events.personal_missions_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_missions_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "Event", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCache", 
    "ISettingsCore", 
    "LVL_RESTRICTED_OPERATIONS_ID", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PMCampaign", 
    "PMOperation", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_TUTOR_FIELDS", 
    "PersonalMission", 
    "PersonalMissionsCache", 
    "PersonalMissionsProgressRequester", 
    "_ALL_SYNCED", 
    "_EVENTS_CACHE_UPDATED", 
    "_PMBranch", 
    "_SETTINGS_SYNCED", 
    "checkForTags", 
    "defaultdict", 
    "dependency", 
    "first", 
    "personal_missions", 
    "processDisabledFlag", 
    "typing", 
    "vehicleRequirementsCheck", 
    "vehicles", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_cache.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_cache.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_cache.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_cache.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_PMCampaign__branch", 
    "_PMCampaign__campaignFinishedQuest", 
    "_PMCampaign__id", 
    "_PMCampaign__info", 
    "_PMCampaign__isFullCompleted", 
    "_PMCampaign__isStarted", 
    "_PMCampaign__isUnlocked", 
    "_PMCampaign__operations", 
    "addOperation", 
    "getCampaignFinishedQuest", 
    "getID", 
    "getName", 
    "getOperations", 
    "getUserDescription", 
    "getUserName", 
    "isFullCompleted", 
    "isStarted", 
    "isUnlocked", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.addOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

### gui.server_events.personal_missions_cache.PMCampaign.getCampaignFinishedQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

### gui.server_events.personal_missions_cache.PMCampaign.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.getOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

### gui.server_events.personal_missions_cache.PMCampaign.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.isFullCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMCampaign.updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hiddenQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 99, 
  "attribute_names": [
    "_PMOperation__achievements", 
    "_PMOperation__bonuses", 
    "_PMOperation__branch", 
    "_PMOperation__disabled", 
    "_PMOperation__finalQuests", 
    "_PMOperation__freeTokensCount", 
    "_PMOperation__freeTokensTotalCount", 
    "_PMOperation__getOperationMissionCategoryIconPath", 
    "_PMOperation__getVehDetailsFromTokens", 
    "_PMOperation__hasRequiredVehicles", 
    "_PMOperation__id", 
    "_PMOperation__info", 
    "_PMOperation__initialQuests", 
    "_PMOperation__isAwardAchieved", 
    "_PMOperation__isPaused", 
    "_PMOperation__isUnlocked", 
    "_PMOperation__isWithAwardListBranch", 
    "_PMOperation__isWithoutAwardListBranch", 
    "_PMOperation__pmPointsMaxCount", 
    "_PMOperation__pmPointsTotalCount", 
    "_PMOperation__quests", 
    "_PMOperation__requiredLevel", 
    "_PMOperation__rewardHonorQuest", 
    "_PMOperation__rewardQuest", 
    "_PMOperation__tokens", 
    "_PMOperation__vehDetails", 
    "addQuest", 
    "getAchievements", 
    "getAllianceID", 
    "getAwardListRewardHonorQuest", 
    "getBonuses", 
    "getBranch", 
    "getBranchName", 
    "getCampaignID", 
    "getChainByClassifierAttr", 
    "getChainClassifier", 
    "getChainDescription", 
    "getChainIcon", 
    "getChainMajorTag", 
    "getChainName", 
    "getChainSize", 
    "getChainSortKey", 
    "getChainTotalTokensCount", 
    "getChainsCount", 
    "getCompletedFinalQuests", 
    "getCompletedQuests", 
    "getFinalQuests", 
    "getFreeTokensCount", 
    "getFreeTokensTotalCount", 
    "getFullCompletedQuests", 
    "getID", 
    "getIconID", 
    "getInProgressQuests", 
    "getInitialQuests", 
    "getIterationChain", 
    "getMaxPmPointsCount", 
    "getName", 
    "getNextOperationIDs", 
    "getPMAwardListVehicleBonus", 
    "getPawnedQuests", 
    "getPrice", 
    "getQuests", 
    "getQuestsByFilter", 
    "getQuestsCount", 
    "getQuestsInChainByFilter", 
    "getRequiredVehicleLevel", 
    "getRewardQuest", 
    "getShortUserName", 
    "getSmallChainIcon", 
    "getTokens", 
    "getTokensCount", 
    "getTokensPawnedCount", 
    "getTotalPmPointsCount", 
    "getTotalTokensCount", 
    "getUserDescription", 
    "getUserName", 
    "getVehDetails", 
    "getVehicleBonus", 
    "hasCollectedAllPoints", 
    "hasRequiredVehicles", 
    "isActive", 
    "isAvailable", 
    "isAwardAchieved", 
    "isCompleted", 
    "isDisabled", 
    "isFullCompleted", 
    "isInProgress", 
    "isPaused", 
    "isStarted", 
    "isUnlocked", 
    "isWithAwardListBranch", 
    "isWithoutAwardListBranch", 
    "setDisabledState", 
    "setRequiredVehicleLevel", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation._PMOperation__getOperationMissionCategoryIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size, classifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.personal_missions_cache.PMOperation._PMOperation__getVehDetailsFromTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hiddenQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.addQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getAllianceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getAwardListRewardHonorQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getBranchName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getCampaignID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getChainByClassifierAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainClassifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainMajorTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainTotalTokensCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getChainsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getCompletedFinalQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getFinalQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getFreeTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getFreeTokensTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getFullCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getInProgressQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getInitialQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getIterationChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getMaxPmPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getNextOperationIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getPMAwardListVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getPawnedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsByFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsInChainByFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getRewardQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

### gui.server_events.personal_missions_cache.PMOperation.getShortUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getSmallChainIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getTokensPawnedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getTotalPmPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getTotalTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.getVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.hasCollectedAllPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.hasRequiredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isAwardAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isFullCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isWithAwardListBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.isWithoutAwardListBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.setDisabledState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.setRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PMOperation.updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qp, hiddenQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PM_TUTOR_FIELDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ONE_BATTLE_OPERATIONS_IDS", 
    "_PersonalMission__campaignID", 
    "_PersonalMission__canBePawned", 
    "_PersonalMission__checkForFlags", 
    "_PersonalMission__checkForStates", 
    "_PersonalMission__conditionsConfig", 
    "_PersonalMission__conditionsProgress", 
    "_PersonalMission__disabled", 
    "_PersonalMission__hasRequiredVehicles", 
    "_PersonalMission__missionConditionState", 
    "_PersonalMission__pmType", 
    "_PersonalMission__pqProgress", 
    "_TankmanBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "areTokensPawned", 
    "canBePawned", 
    "canBeSelected", 
    "clearConditionState", 
    "getAddQuestID", 
    "getBonuses", 
    "getCampaignID", 
    "getChainID", 
    "getConditionsConfig", 
    "getConditionsProgress", 
    "getDummyHeaderType", 
    "getGeneralQuestID", 
    "getInternalID", 
    "getMainQuestID", 
    "getMajorTag", 
    "getOperationID", 
    "getPMType", 
    "getPawnCost", 
    "getQuestBranch", 
    "getQuestBranchName", 
    "getQuestClassifier", 
    "getShortUserName", 
    "getTankmanBonus", 
    "getUserAdvice", 
    "getUserDescription", 
    "getUserName", 
    "getUserType", 
    "getVehMaxLevel", 
    "getVehMinLevel", 
    "hasAdditionalConditions", 
    "hasCompletedAllMissionConditions", 
    "hasCompletedUniqueBattleConditions", 
    "hasProgress", 
    "hasRequiredVehicles", 
    "isAmongUsedQuestVehicle", 
    "isAvailable", 
    "isAvailableToPerform", 
    "isCompleted", 
    "isDisabled", 
    "isDone", 
    "isFinal", 
    "isFullCompleted", 
    "isInProgress", 
    "isInitial", 
    "isMainCompleted", 
    "isOnPause", 
    "isOneBattleQuest", 
    "isUnlocked", 
    "needToGetAddReward", 
    "needToGetAllReward", 
    "needToGetMainReward", 
    "needToGetReward", 
    "needToGetTankWoman", 
    "setCanBePawned", 
    "setDisabledState", 
    "setMissionConditionState", 
    "setRequiredVehiclesPresence", 
    "updatePqStateInBattle", 
    "updateProgress"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagsToCheck)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *statesToCheck)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission._TankmanBonus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmanBonus(tankman, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.areTokensPawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.canBePawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.canBeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.clearConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getAddQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getCampaignID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getConditionsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getConditionsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getDummyHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getGeneralQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getInternalID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getMainQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getMajorTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getPMType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getPawnCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getQuestBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getQuestBranchName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getQuestClassifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.getShortUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getTankmanBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getUserAdvice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getVehMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.getVehMinLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.hasAdditionalConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.hasCompletedAllMissionConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.hasCompletedUniqueBattleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_cache.PersonalMission.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.hasRequiredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isAmongUsedQuestVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isAvailableToPerform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isFullCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isMainCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isOnPause

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.isOneBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.needToGetAddReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.needToGetAllReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.needToGetMainReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.needToGetReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.needToGetTankWoman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.setCanBePawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canBePawned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.setDisabledState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.setMissionConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, progressID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.setRequiredVehiclesPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasRequiredVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMission.updatePqStateInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pqState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_cache.PersonalMission.updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "_PersonalMissionsCache__cacheQuestRequirement", 
    "_PersonalMissionsCache__clearCaches", 
    "_PersonalMissionsCache__lobbyContext", 
    "_PersonalMissionsCache__makeCampaign", 
    "_PersonalMissionsCache__makeOperation", 
    "_PersonalMissionsCache__makeQuest", 
    "_PersonalMissionsCache__onSettingsCacheSynced", 
    "_PersonalMissionsCache__settingsCache", 
    "_PersonalMissionsCache__settingsCore", 
    "_PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount", 
    "_PersonalMissionsCache__updateVehLevelRestrictions", 
    "_PersonalMissionsCache__updateVehRequirementsCache", 
    "fini", 
    "getActiveCampaigns", 
    "getActiveOperations", 
    "getActualQuests", 
    "getAllCampaigns", 
    "getAllOperations", 
    "getAllQuests", 
    "getAllSelectedQuests", 
    "getAllTokens", 
    "getCampaignsForBranch", 
    "getDisabledPMOperations", 
    "getFreeTokensCount", 
    "getIncompleteOperation", 
    "getLastActiveOperationID", 
    "getOperationPmPointsData", 
    "getOperationsForBranch", 
    "getPawnedTokensCount", 
    "getQuestsForBranch", 
    "getQuestsProgress", 
    "getSelectedQuestsForBranch", 
    "getStartedOperations", 
    "getTokensForBranch", 
    "getVehicleLevelRestrictions", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "hasVehicleForQuests", 
    "init", 
    "isBranchWithAwardListActive", 
    "isBranchWithoutAwardListActive", 
    "isCampaignActive", 
    "isEnabled", 
    "isQuestsProgressSynced", 
    "isWithoutAwardListBranchActivated", 
    "itemsCache", 
    "mayPawnQuest", 
    "questsProgressRequest", 
    "stop", 
    "update", 
    "updateDisabledStateForQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, q, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__clearCaches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, questData, pmID, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveCampaigns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActualQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllCampaigns

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllSelectedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getCampaignsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getDisabledPMOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getFreeTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getIncompleteOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getLastActiveOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationPmPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getPawnedTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getSelectedQuestsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getStartedOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getTokensForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getVehicleLevelRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasVehicleForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithAwardListActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithoutAwardListActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isCampaignActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isQuestsProgressSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isWithoutAwardListBranchActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.mayPawnQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.questsProgressRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsCache.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.PersonalMissionsCache.updateDisabledStateForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache"
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PersonalMissionProgress", 
    "_DefaultLastWomanIDs", 
    "_PersonalMissionsProgressRequester__getQuestsData", 
    "_PersonalMissionsProgressRequester__getReqularProgress", 
    "clear", 
    "getActiveCampaigns", 
    "getConditionsProgressByID", 
    "getPersonalMissionProgress", 
    "getPersonalMissionsFreeSlots", 
    "getSelectedPersonalMissionsIDs", 
    "getTankmanLastIDs", 
    "isCampaignActive", 
    "request"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.PersonalMissionProgress

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

PersonalMissionProgress(state, flags, selected, unlocked, pawned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getActiveCampaigns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getConditionsProgressByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionsProgressID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pqType, personalMissionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getTankmanLastIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.isCampaignActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester"
}

**Additional Topics:** Client-Server Communication

### gui.server_events.personal_missions_cache._ALL_SYNCED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache._EVENTS_CACHE_UPDATED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache._PMBranch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "branch", 
    "campaigns", 
    "clear", 
    "freeTokensCount", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "operations", 
    "pawnedTokensCount", 
    "quests", 
    "questsProgress", 
    "stop", 
    "vehRequirementsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache._PMBranch.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache._PMBranch"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache._PMBranch.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache._PMBranch"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache._SETTINGS_SYNCED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_cache.defaultdict"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.processDisabledFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collection, disabledIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.vehicleRequirementsCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_cache.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.personal_missions_cache.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.server_events.personal_missions_cache.defaultdict - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.defaultdict.copy (Runtime class dictionary)
- gui.server_events.personal_missions_cache._PMBranch - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache._PMBranch - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache._PMBranch.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache._PMBranch - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache._PMBranch.stop (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **INHERITS** -> gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getConditionsProgressByID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getTankmanLastIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.request (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.isCampaignActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.PersonalMissionProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.addOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.isStarted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getCampaignFinishedQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMCampaign.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.personal_missions_cache.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.setSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.getVersion (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.setVersion (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCache.settings (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.getSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.isSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCache.delSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- gui.server_events.personal_missions_cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.IItemsCache.items (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.IItemsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.IItemsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getTotalPmPointsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getCompletedFinalQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getInitialQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainClassifier (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.setDisabledState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getAchievements (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getCampaignID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation._PMOperation__getVehDetailsFromTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getAllianceID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isDisabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isStarted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainByClassifierAttr (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getFullCompletedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getPawnedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getFreeTokensTotalCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isWithAwardListBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.setRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getShortUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getPMAwardListVehicleBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getIterationChain (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getRewardQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getQuestsInChainByFilter (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getVehDetails (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isPaused (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getAwardListRewardHonorQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getIconID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getQuestsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainSortKey (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isWithoutAwardListBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getMaxPmPointsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getVehicleBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getInProgressQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.addQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getFinalQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation._PMOperation__getOperationMissionCategoryIconPath (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainSize (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getSmallChainIcon (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getPrice (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getQuestsByFilter (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getTotalTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainMajorTag (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isAwardAchieved (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isInProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.hasCollectedAllPoints (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getTokensPawnedCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getBranchName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getCompletedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainTotalTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.isAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getNextOperationIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PMOperation.getChainIcon (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithAwardListActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__clearCaches (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getPawnedTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithoutAwardListActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isCampaignActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getSelectedQuestsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.questsProgressRequest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationPmPointsData (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getVehicleLevelRestrictions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.updateDisabledStateForQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isQuestsProgressSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForSelect (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.mayPawnQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.hasVehicleForQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.stop (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllSelectedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getIncompleteOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getStartedOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getCampaignsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.isWithoutAwardListBranchActivated (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getDisabledPMOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getTokensForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getActualQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache.getLastActiveOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCore.isReady (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.applySetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.packSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.getSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCore.storages (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.ISettingsCore.options (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.applySettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_cache.PersonalMission.isOnPause (Runtime property descriptor)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isInitial (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isDisabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission._TankmanBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isDone (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isFinal (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getInternalID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getPMType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.canBePawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.hasProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.isInProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getUserType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission - **DECLARES_METHOD** -> gui.server_events.personal_missions_cache.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.server_events.personal_missions_cache - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.server_events.personal_missions_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.personal_missions_cache.PM_TUTOR_FIELDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)