# gui.game_control.collections_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.collections_controller
- **Objects:** 213
- **Updated:** 2026-12-02 11:05:15

## Objects

### gui.game_control.collections_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/collections_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "COLLECTIONS_SECTION", 
    "COLLECTION_ITEM_PREFIX_NAME", 
    "COLLECTION_WAS_ENABLED", 
    "CollectionsConfig", 
    "CollectionsSystemController", 
    "Configs", 
    "EntitlementsCache", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "ICollectionsSystemController", 
    "IItemsCache", 
    "ILobbyContext", 
    "OrderedDict", 
    "SYS_MESSAGE_TYPE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_collectionsRelatedItems", 
    "g_messengerEvents", 
    "isItemNew", 
    "itervalues", 
    "logging", 
    "makeCacheMgr", 
    "makeCollectionItemEntitlementName", 
    "makeCollectionRewardEntitlementName", 
    "serverSettingsChangeListener", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.AccountSettings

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

### gui.game_control.collections_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.collections_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.collections_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.collections_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.collections_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.collections_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.collections_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.COLLECTIONS_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collections

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.collections_controller.COLLECTION_ITEM_PREFIX_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cllc_item

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.COLLECTION_WAS_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsWasEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.CollectionsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CollectionsConfig__packCollectionConfigs", 
    "_CollectionsConfig__rawData", 
    "getCollection", 
    "getRawData", 
    "replace"
  ], 
  "bases": [
    "collections_common.CollectionsConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.CollectionsConfig._CollectionsConfig__packCollectionConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dataToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.CollectionsConfig.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.CollectionsConfig.getRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.CollectionsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.CollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_CollectionsSystemController__getConfig", 
    "_CollectionsSystemController__getRawConfig", 
    "_CollectionsSystemController__getWasEnabled", 
    "_CollectionsSystemController__itemsCache", 
    "_CollectionsSystemController__lobbyContext", 
    "_CollectionsSystemController__onCacheUpdated", 
    "_CollectionsSystemController__onChatMessageReceived", 
    "_CollectionsSystemController__onEmergencyModeChanged", 
    "_CollectionsSystemController__onServerSettingsChanged", 
    "_CollectionsSystemController__stop", 
    "_CollectionsSystemController__updateAvailability", 
    "_CollectionsSystemController__updateRelatedItems", 
    "_CollectionsSystemController__updateWasEnabled", 
    "_getCallbacks", 
    "_getEvents", 
    "cache", 
    "fini", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.ICollectionsSystemController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getRawConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getWasEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onChatMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onEmergencyModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateRelatedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateWasEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.CollectionsSystemController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.collections_controller.CollectionsSystemController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.CollectionsSystemController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.CollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.collections_controller.EntitlementsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_EntitlementsCache__balanceCache", 
    "_EntitlementsCache__clearAbsentEntitlements", 
    "_EntitlementsCache__clearPendingEntitlements", 
    "_EntitlementsCache__createEntitlementFromResponse", 
    "_EntitlementsCache__getPendingEntitlementTags", 
    "_EntitlementsCache__isInited", 
    "_EntitlementsCache__isSyncing", 
    "_EntitlementsCache__pendingEntitlementAttempts", 
    "_EntitlementsCache__processPendingEntitlements", 
    "_EntitlementsCache__request", 
    "_EntitlementsCache__retryCallback", 
    "_EntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "getCollectionBalance", 
    "update", 
    "updateAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__clearAbsentEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__clearPendingEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__createEntitlementFromResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__getPendingEntitlementTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__processPendingEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.collections_controller.EntitlementsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache.getCollectionBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementCode, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EntitlementsCache.updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EntitlementsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.collections_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.collections_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.collections_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.collections_controller.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.collections_controller.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ICollectionsSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.collections_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.collections_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.collections_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.collections_controller.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.collections_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.collections_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.isItemNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.makeCacheMgr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.makeCollectionItemEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.collections_controller.makeCollectionRewardEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.collections_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.collections_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.collections_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.collections_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.collections_controller.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.keys (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.iteritems (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.update (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.pop (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.move_to_end (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.popitem (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.copy (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.iterkeys (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.fromkeys (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.setdefault (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.items (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.clear (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.values (Runtime class dictionary)
- gui.game_control.collections_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.collections_controller.OrderedDict.itervalues (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.ICollectionsSystemController (Runtime class __bases__)
- gui.game_control.collections_controller.CollectionsSystemController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateAvailability (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__stop (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onEmergencyModeChanged (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getCollection (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.fini (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._getCallbacks (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.CollectionsSystemController.cache (Runtime property descriptor)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateRelatedItems (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onCacheUpdated (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__updateWasEnabled (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getRawConfig (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.onDisconnected (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.onLobbyInited (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getWasEnabled (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__onChatMessageReceived (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._getEvents (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController._CollectionsSystemController__getConfig (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getCollections (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache.updateAll (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__clearPendingEntitlements (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache.getCollectionBalance (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache.getBalance (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__request (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache.update (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__clearAbsentEntitlements (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__processPendingEntitlements (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache._EntitlementsCache__getPendingEntitlementTags (Runtime class dictionary)
- gui.game_control.collections_controller.EntitlementsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.EntitlementsCache.clear (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.collections_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.collections_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.collections_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.collections_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.game_control.collections_controller.ICollectionsSystemController - **DECLARES_METHOD** -> gui.game_control.collections_controller.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.game_control.collections_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.collections_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.collections_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.collections_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.collections_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.collections_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.collections_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.collections_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.collections_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.collections_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.collections_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.collections_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.collections_controller.CollectionsConfig - **INHERITS** -> collections_common.CollectionsConfig (Runtime class __bases__)
- gui.game_control.collections_controller.CollectionsConfig - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsConfig.replace (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsConfig - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsConfig.getRawData (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsConfig - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsConfig.getCollection (Runtime class dictionary)
- gui.game_control.collections_controller.CollectionsConfig - **DECLARES_METHOD** -> gui.game_control.collections_controller.CollectionsConfig._CollectionsConfig__packCollectionConfigs (Runtime class dictionary)
- gui.game_control.collections_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.collections_controller.Configs - **DECLARES_METHOD** -> gui.game_control.collections_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.collections_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.collections_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.collections_controller.Event - **DECLARES_METHOD** -> gui.game_control.collections_controller.Event.clear (Runtime class dictionary)