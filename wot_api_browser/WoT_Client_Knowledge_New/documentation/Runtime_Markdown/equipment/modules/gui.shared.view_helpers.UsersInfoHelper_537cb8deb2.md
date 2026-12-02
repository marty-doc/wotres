# gui.shared.view_helpers.UsersInfoHelper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.view_helpers.UsersInfoHelper
- **Objects:** 116
- **Updated:** 2026-12-02 11:17:35

## Objects

### gui.shared.view_helpers.UsersInfoHelper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/view_helpers/UsersInfoHelper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "Event", 
    "IGR_TYPE", 
    "ILobbyContext", 
    "LOG_DEBUG", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SharedUserEntity", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersInfoController", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "g_settings", 
    "logging", 
    "proto_getter", 
    "shared_fmts"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.Event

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

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.view_helpers.UsersInfoHelper.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.Event"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.view_helpers.UsersInfoHelper.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Clans and Team Play, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.UsersInfoHelper.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### gui.shared.view_helpers.UsersInfoHelper.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getGlobalRatings", 
    "_getHandlerByRequestType", 
    "_getNicknames", 
    "_getRequestTimeOut", 
    "fini", 
    "proto", 
    "requestGlobalRatings", 
    "requestNicknames", 
    "usersStorage"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getGlobalRatings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Events and Handlers

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getNicknames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Missions and Objectives

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestGlobalRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Missions and Objectives

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestNicknames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Missions and Objectives

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

**Additional Topics:** User Interface, Client-Server Communication

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface, Client-Server Communication

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface, Client-Server Communication

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.view_helpers.UsersInfoHelper.defaultdict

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

**Additional Topics:** User Interface, Client-Server Communication

### gui.shared.view_helpers.UsersInfoHelper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.defaultdict"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.proto_getter"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.view_helpers.UsersInfoHelper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.defaultdict - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.defaultdict.copy (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.reduce (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.all (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isClanMember (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getCachedData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage._setCachedData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getList (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.switch (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.isOnline (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.getGOS (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.update (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **IMPORTS** -> gui.shared.formatters (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getNicknames (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getHandlerByRequestType (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestGlobalRatings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getRequestTimeOut (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getGlobalRatings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestNicknames (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.view_helpers.UsersInfoHelper.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.proto_getter - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.proto_getter.get (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.Event - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.Event.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.update (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)