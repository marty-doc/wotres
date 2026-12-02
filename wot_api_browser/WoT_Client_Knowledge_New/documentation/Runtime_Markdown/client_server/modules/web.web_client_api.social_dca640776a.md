# web.web_client_api.social

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.social
- **Objects:** 109
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.social

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/social/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "Field", 
    "ILobbyContext", 
    "MessengerStorageDescriptor", 
    "MutualFriendsFindCriteria", 
    "SPA_ID_TYPES", 
    "SocialWebApi", 
    "USER_TAG", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "W2CSchema", 
    "_OnlineStatus", 
    "_PlayerStatusSchema", 
    "absolute_import", 
    "dependency", 
    "g_clanCache", 
    "getStatuses", 
    "isPlayerAccount", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.Field"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.Field"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, Social Features and Communication

### web.web_client_api.social.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.social.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### web.web_client_api.social.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### web.web_client_api.social.MutualFriendsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.FriendsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.MutualFriendsFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.MutualFriendsFindCriteria"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.SocialWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "friendsStatus", 
    "getHandlers", 
    "getPlayerInfo", 
    "isPlayerOnline", 
    "lobbyContext", 
    "usersStorage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.SocialWebApi.friendsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.SocialWebApi"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.SocialWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.social.SocialWebApi.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.SocialWebApi.isPlayerOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.USER_TAG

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### web.web_client_api.social.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.social.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social._OnlineStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BUSY", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social._PlayerStatusSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "player_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.getStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (users)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.social.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- web.web_client_api.social.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.social.SocialWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.SocialWebApi - **DECLARES_METHOD** -> web.web_client_api.social.SocialWebApi.getPlayerInfo (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi - **DECLARES_METHOD** -> web.web_client_api.social.SocialWebApi.isPlayerOnline (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi - **DECLARES_METHOD** -> web.web_client_api.social.SocialWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi - **DECLARES_METHOD** -> web.web_client_api.social.SocialWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.social - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- web.web_client_api.social._PlayerStatusSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.social.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getCredentials (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getRegionCode (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getServerSettings (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_PROPERTY** -> web.web_client_api.social.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isAccountComplete (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getPeripheryName (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.setCredentials (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.update (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.setServerSettings (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.setAccountComplete (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getBattlesCount (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.clear (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.getGuiCtx (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext - **DECLARES_PROPERTY** -> web.web_client_api.social.ILobbyContext.collectUiStats (Runtime property descriptor)
- web.web_client_api.social.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.social.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.social.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.USER_TAG - **DECLARES_METHOD** -> web.web_client_api.social.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG - **DECLARES_METHOD** -> web.web_client_api.social.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG - **DECLARES_METHOD** -> web.web_client_api.social.USER_TAG.filterSharedTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG - **DECLARES_METHOD** -> web.web_client_api.social.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- web.web_client_api.social.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- web.web_client_api.social.MessengerStorageDescriptor - **DECLARES_METHOD** -> web.web_client_api.social.MessengerStorageDescriptor.get (Runtime class dictionary)
- web.web_client_api.social.MutualFriendsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- web.web_client_api.social.MutualFriendsFindCriteria - **DECLARES_METHOD** -> web.web_client_api.social.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- web.web_client_api.social.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.Field - **DECLARES_METHOD** -> web.web_client_api.social.Field.hasType (Runtime class dictionary)
- web.web_client_api.social.Field - **DECLARES_METHOD** -> web.web_client_api.social.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getEmptyGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.reduce (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.all (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getGroupsDict (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.removeUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.isGroupEmpty (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getCount (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage._getServerRevKey (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.removeTags (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.markAsBreaker (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getOpenedGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.setOpenedGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.setUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.setClanMembersList (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.clearBreakers (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.isClanMember (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getUserGuiType (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage._getCachedData (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage._setCachedData (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.addUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.clear (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getList (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.switch (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.isGroupExists (Runtime class dictionary)
- web.web_client_api.social.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.social.UsersStorage.addEmptyGroup (Runtime class dictionary)
- web.web_client_api.social._OnlineStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.social.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.fini (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getUserName (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.clear (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getUserTags (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getUserRating (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.social.UsersInfoHelper.getContact (Runtime class dictionary)
- web.web_client_api.social - **IMPORTS** -> BigWorld (Runtime module namespace reference)