# gui.collection.account_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.collection.account_settings
- **Objects:** 122
- **Updated:** 2026-12-02 11:04:52

## Objects

### gui.collection.account_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/account_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "AccountSettings", 
    "COLLECTIONS_INTRO_SHOWN", 
    "COLLECTIONS_NOTIFICATIONS", 
    "COLLECTIONS_SECTION", 
    "COLLECTIONS_TAB_SHOWN_IDS", 
    "COLLECTIONS_TAB_SHOWN_NEW_ITEMS", 
    "COLLECTIONS_UPDATED_ENTRY_SEEN", 
    "COLLECTION_RENEW_SEEN", 
    "COLLECTION_SHOWN_NEW_ITEMS", 
    "COLLECTION_SHOWN_NEW_ITEMS_COUNT", 
    "COLLECTION_SHOWN_NEW_REWARDS", 
    "COLLECTION_START_SEEN", 
    "COLLECTION_TUTORIAL_COMPLETED", 
    "EVENT_BUS_SCOPE", 
    "ICollectionsSystemController", 
    "LAST_SHOWN_COLLECTION_BALANCE", 
    "LAST_SHOWN_NEW_COLLECTION", 
    "SHOWN_COMPLETED_COLLECTIONS", 
    "addIntoCollectionsSection", 
    "events", 
    "existsInCollectionsSection", 
    "g_eventBus", 
    "getCollectionsSettings", 
    "getCollectionsTabCounter", 
    "getLastShownCollectionBalance", 
    "getShownNewItemsCount", 
    "isCollectionRenewSeen", 
    "isCollectionStartedSeen", 
    "isCollectionsUpdatedEntrySeen", 
    "isCompletedCollectionShown", 
    "isIntroShown", 
    "isItemNew", 
    "isNewCollection", 
    "isRewardNew", 
    "isTutorialCompleted", 
    "replace_none_kwargs", 
    "resetCollectionsTabCounter", 
    "setCollectionRenewSeen", 
    "setCollectionSettings", 
    "setCollectionStartedSeen", 
    "setCollectionTutorialCompleted", 
    "setCollectionsUpdatedEntrySeen", 
    "setIntroShown", 
    "setItemShown", 
    "setLastShownCollectionBalance", 
    "setLastShownNewCollection", 
    "setRewardShown", 
    "setShownCompletedCollection", 
    "setShownNewItemsCount"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings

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

### gui.collection.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.account_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.account_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.collection.account_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.collection.account_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTIONS_INTRO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsIntroShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTIONS_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsNotifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.collection.account_settings.COLLECTIONS_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collections

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.account_settings.COLLECTIONS_TAB_SHOWN_IDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsTabShownIds

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTIONS_TAB_SHOWN_NEW_ITEMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsTabShownNewItems

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTIONS_UPDATED_ENTRY_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsUpdatedEntryNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_RENEW_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionRenewNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_ITEMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionNewItems

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_ITEMS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionNewItemsCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionsNewRewards

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_START_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionStartNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.COLLECTION_TUTORIAL_COMPLETED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectionTutorialCompleted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.ICollectionsSystemController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.collection.account_settings.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.collection.account_settings.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.collection.account_settings.LAST_SHOWN_COLLECTION_BALANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastShownCollectionBalance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.LAST_SHOWN_NEW_COLLECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastShownNewColLection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.SHOWN_COMPLETED_COLLECTIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shownCompletedCollections

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.addIntoCollectionsSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.account_settings.existsInCollectionsSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.account_settings.getCollectionsSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.getCollectionsTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.getLastShownCollectionBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.getShownNewItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isCollectionRenewSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isCollectionStartedSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isCollectionsUpdatedEntrySeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isCompletedCollectionShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isItemNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isNewCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isRewardNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.isTutorialCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.resetCollectionsTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setCollectionRenewSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setCollectionSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setCollectionStartedSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setCollectionTutorialCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setCollectionsUpdatedEntrySeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setItemShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setLastShownCollectionBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setLastShownNewCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setRewardShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setShownCompletedCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.collection.account_settings.setShownNewItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.collection.account_settings - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.collection.account_settings.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.collection.account_settings.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.account_settings.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.collection.account_settings.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.account_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setManualData (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._getValue (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setCounters (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.clearCache (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getCounters (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._readSection (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getFilter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.convert (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setFilter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getManualData (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings._setValue (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings - **DECLARES_METHOD** -> gui.collection.account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)