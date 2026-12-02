# account_helpers.dog_tags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.dog_tags
- **Objects:** 91
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.dog_tags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/dog_tags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "BigWorld", 
    "DT_PDATA_KEY", 
    "DisplayableDogTag", 
    "DogTagComponent", 
    "DogTags", 
    "Event", 
    "ExtraDataStorage", 
    "PlayerDogTag", 
    "PlayerDogTagStorage", 
    "ProgressStorage", 
    "Settings", 
    "UnlockedComponentsStorage", 
    "_logger", 
    "absolute_import", 
    "componentConfigAdapter", 
    "iteritems", 
    "logging", 
    "partial", 
    "settings_constants", 
    "synchronizeDicts", 
    "typing", 
    "userSettings"
  ]
}

### account_helpers.dog_tags.AccountSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AccountSyncData__clearPersistentCache", 
    "_AccountSyncData__getNextSyncID", 
    "_AccountSyncData__notifySubscribers", 
    "_AccountSyncData__onSyncComplete", 
    "_AccountSyncData__onSyncResponse", 
    "_AccountSyncData__savePersistentCache", 
    "_AccountSyncData__sendSyncRequest", 
    "_resynchronize", 
    "_synchronize", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "updatePersistentCache", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__clearPersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__getNextSyncID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__notifySubscribers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Events and Handlers, Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__savePersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__sendSyncRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqID, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### account_helpers.dog_tags.AccountSyncData._resynchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData._synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData.updatePersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext, isFullSync)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.AccountSyncData.waitForSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.AccountSyncData"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.DT_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dogTags

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.dog_tags.DisplayableDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.DisplayableDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag"
}

### account_helpers.dog_tags.DisplayableDogTag.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag"
}

**Additional Topics:** Clans and Team Play

### account_helpers.dog_tags.DisplayableDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DisplayableDogTag.getNickName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag"
}

### account_helpers.dog_tags.DogTagComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "compId", 
    "componentDefinition", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTagComponent.compId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTagComponent.componentDefinition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface, XML and Game Configuration

### account_helpers.dog_tags.DogTagComponent.grade

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTagComponent.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.DogTags._DogTags__handleResetNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### account_helpers.dog_tags.DogTags._DogTags__handleSynchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### account_helpers.dog_tags.DogTags._DogTags__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.DogTags._makeDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (clanProfile, playerDT)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.equipDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (background, engraving)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.getDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getDisplayableDTForComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.getDogTagComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Crew and Skills

### account_helpers.dog_tags.DogTags.getUnlockedComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getUnseenComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getUnseenCoupledComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.getUnseenCustomizableComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.DogTags.lockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.setProgressDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Client-Server Communication

### account_helpers.dog_tags.DogTags.unlockAllComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.unlockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.DogTags.updatePlayerDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.updateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

### account_helpers.dog_tags.DogTags.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVictimsDogTag, showDogTagToKiller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.DogTags"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.dog_tags.Event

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

**Additional Topics:** Events and Handlers

### account_helpers.dog_tags.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.Event"
}

**Additional Topics:** Events and Handlers

### account_helpers.dog_tags.ExtraDataStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "getSkillData", 
    "key", 
    "skillDataKey"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.ExtraDataStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage"
}

### account_helpers.dog_tags.ExtraDataStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage"
}

### account_helpers.dog_tags.ExtraDataStorage.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage"
}

**Additional Topics:** Crew and Skills

### account_helpers.dog_tags.PlayerDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag"
}

### account_helpers.dog_tags.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag"
}

### account_helpers.dog_tags.PlayerDogTagStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buildComponentForAccount", 
    "buildPlayerDogTag", 
    "default", 
    "empty", 
    "get", 
    "getData", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.PlayerDogTagStorage.buildComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.PlayerDogTagStorage.buildPlayerDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

### account_helpers.dog_tags.PlayerDogTagStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

### account_helpers.dog_tags.PlayerDogTagStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

### account_helpers.dog_tags.PlayerDogTagStorage.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

### account_helpers.dog_tags.PlayerDogTagStorage.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage"
}

### account_helpers.dog_tags.ProgressStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "get", 
    "getAllItems", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.ProgressStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ProgressStorage"
}

### account_helpers.dog_tags.ProgressStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ProgressStorage"
}

### account_helpers.dog_tags.ProgressStorage.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ProgressStorage"
}

### account_helpers.dog_tags.ProgressStorage.getAllItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.ProgressStorage"
}

### account_helpers.dog_tags.Settings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SHOW_DT_TO_KILLER", 
    "SHOW_VICTIMS_DT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.dog_tags.Settings._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.Settings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.dog_tags.UnlockedComponentsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "getAll", 
    "isUnlocked", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.UnlockedComponentsStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.UnlockedComponentsStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.UnlockedComponentsStorage.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags.UnlockedComponentsStorage.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### account_helpers.dog_tags._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.dog_tags.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### account_helpers.dog_tags.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.dog_tags.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.dog_tags.DisplayableDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DisplayableDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.DisplayableDogTag.getClanTag (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.DisplayableDogTag.getNickName (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.DisplayableDogTag.fromDict (Runtime class dictionary)
- account_helpers.dog_tags.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.Settings - **INHERITS** -> enum.Enum (Runtime class __bases__)
- account_helpers.dog_tags.Settings - **DECLARES_METHOD** -> account_helpers.dog_tags.Settings._member_type_ (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.PlayerDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTag.getComponentByType (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTag.fromDict (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTag.toDict (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTag.getComponentIter (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.buildPlayerDogTag (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.get (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.buildComponentForAccount (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.PlayerDogTagStorage.getData (Runtime class dictionary)
- account_helpers.dog_tags - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.dog_tags - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- account_helpers.dog_tags.DogTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.unlockComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags._DogTags__handleSynchNotifications (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.isSynchronized (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.setAccount (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.updateSetting (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.setProgressDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getDisplayableDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags._DogTags__onGetCacheResponse (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags._DogTags__handleResetNotifications (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getCache (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getUnlockedComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getUnseenCustomizableComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.unlockAllComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.equipDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getDisplayableDTForComponents (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getDogTagComponentForAccount (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.updateSettings (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.synchronize (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.updatePlayerDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getUnseenComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getSkillData (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getComponentProgress (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags._makeDisplayableDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.getUnseenCoupledComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags - **DECLARES_METHOD** -> account_helpers.dog_tags.DogTags.lockComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.dog_tags.ProgressStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.ProgressStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ProgressStorage.getAllItems (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ProgressStorage.get (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ProgressStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ProgressStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.ExtraDataStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ExtraDataStorage.getSkillData (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ExtraDataStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.ExtraDataStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.DogTagComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DogTagComponent - **DECLARES_PROPERTY** -> account_helpers.dog_tags.DogTagComponent.grade (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent - **DECLARES_PROPERTY** -> account_helpers.dog_tags.DogTagComponent.compId (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent - **DECLARES_PROPERTY** -> account_helpers.dog_tags.DogTagComponent.value (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent - **DECLARES_PROPERTY** -> account_helpers.dog_tags.DogTagComponent.componentDefinition (Runtime property descriptor)
- account_helpers.dog_tags - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- account_helpers.dog_tags.UnlockedComponentsStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.UnlockedComponentsStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.UnlockedComponentsStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.UnlockedComponentsStorage.getAll (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.UnlockedComponentsStorage.isUnlocked (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage - **DECLARES_METHOD** -> account_helpers.dog_tags.UnlockedComponentsStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.dog_tags - **IMPORTS** -> dog_tags_common.settings_constants (Runtime module namespace reference)
- account_helpers.dog_tags - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.dog_tags.AccountSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncResponse (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData.waitForSync (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__notifySubscribers (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData.setAccount (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__clearPersistentCache (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__sendSyncRequest (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._synchronize (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncComplete (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__getNextSyncID (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._resynchronize (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData.updatePersistentCache (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData - **DECLARES_METHOD** -> account_helpers.dog_tags.AccountSyncData._AccountSyncData__savePersistentCache (Runtime class dictionary)
- account_helpers.dog_tags - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- account_helpers.dog_tags.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- account_helpers.dog_tags.Event - **DECLARES_METHOD** -> account_helpers.dog_tags.Event.clear (Runtime class dictionary)