# gui.game_control.anonymizer_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.anonymizer_controller
- **Objects:** 89
- **Updated:** 2026-12-02 11:05:11

## Objects

### gui.game_control.anonymizer_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/anonymizer_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AnonymizerController", 
    "BigWorld", 
    "ContactsUploader", 
    "Event", 
    "IAnonymizerController", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "SystemMessages", 
    "_RSettingsError", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_AnonymizerController__addListeners", 
    "_AnonymizerController__clear", 
    "_AnonymizerController__isAnonymized", 
    "_AnonymizerController__isEnabled", 
    "_AnonymizerController__isInBattle", 
    "_AnonymizerController__isRestricted", 
    "_AnonymizerController__itemsCache", 
    "_AnonymizerController__lobbyContext", 
    "_AnonymizerController__onAnonymizedStateChanged", 
    "_AnonymizerController__onCacheSPAChanged", 
    "_AnonymizerController__onContactsFeedback", 
    "_AnonymizerController__onServerSettingsChanged", 
    "_AnonymizerController__onSetAnonymizedResponse", 
    "_AnonymizerController__processContacts", 
    "_AnonymizerController__pushChangeUnavailableMessage", 
    "_AnonymizerController__removeListeners", 
    "_AnonymizerController__update", 
    "_AnonymizerController__uploader", 
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAnonymizerController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onAnonymizedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onCacheSPAChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onContactsFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onSetAnonymizedResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__processContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__pushChangeUnavailableMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.AnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ContactsUploader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ContactsUploader__arenaUniqueID", 
    "_ContactsUploader__callbackID", 
    "_ContactsUploader__idToActions", 
    "_ContactsUploader__idToNames", 
    "_ContactsUploader__onFlushResponse", 
    "_ContactsUploader__tryUploadContact", 
    "_flushArenaRelations", 
    "_onShadowActionDone", 
    "_onShadowActionFailed", 
    "arenaUniqueID", 
    "fini", 
    "init", 
    "isProcessing", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__onFlushResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, resultID, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__tryUploadContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader._flushArenaRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, actionID, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ContactsUploader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader.isProcessing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.anonymizer_controller.ContactsUploader.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, contactsBlob)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.ContactsUploader.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.anonymizer_controller.Event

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

### gui.game_control.anonymizer_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache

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

### gui.game_control.anonymizer_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.anonymizer_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ILobbyContext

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

### gui.game_control.anonymizer_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.anonymizer_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.anonymizer_controller.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.anonymizer_controller._RSettingsError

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### gui.game_control.anonymizer_controller._logger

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

### gui.game_control.anonymizer_controller.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.anonymizer_controller.AnonymizerController - **INHERITS** -> skeletons.gui.game_control.IAnonymizerController (Runtime class __bases__)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__removeListeners (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__processContacts (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.onDisconnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onCacheSPAChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.onConnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onContactsFeedback (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.setAnonymized (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__pushChangeUnavailableMessage (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onAnonymizedStateChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.AnonymizerController.isEnabled (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.onLobbyInited (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.AnonymizerController.isInBattle (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onSetAnonymizedResponse (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.AnonymizerController.isAnonymized (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.AnonymizerController.isRestricted (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__addListeners (Runtime class dictionary)
- gui.game_control.anonymizer_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.anonymizer_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.anonymizer_controller.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.anonymizer_controller.IAnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.game_control.anonymizer_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.anonymizer_controller.ContactsUploader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionFailed (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionDone (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__onFlushResponse (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.ContactsUploader.arenaUniqueID (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader.stop (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__tryUploadContact (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader.fini (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader.start (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader.init (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.ContactsUploader.isProcessing (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ContactsUploader - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ContactsUploader._flushArenaRelations (Runtime class dictionary)
- gui.game_control.anonymizer_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.anonymizer_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.anonymizer_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.anonymizer_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.anonymizer_controller.Event - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.Event.clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.anonymizer_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.anonymizer_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.anonymizer_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)