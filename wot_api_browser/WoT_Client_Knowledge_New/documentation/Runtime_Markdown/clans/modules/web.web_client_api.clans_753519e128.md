# web.web_client_api.clans

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/web.web_client_api.clans
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.clans

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/clans/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ClansWebApi", 
    "IClanNotificationController", 
    "IWebController", 
    "MutualFriendsFindCriteria", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "g_clanCache", 
    "getStatuses", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClansWebApi__notificationCtrl", 
    "_ClansWebApi__webCtrl", 
    "friendsStatus", 
    "getClanInfo", 
    "getHandlers", 
    "getNewsCounters", 
    "membersOnline", 
    "membersStatus", 
    "setNewsCounter", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi.friendsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.clans.ClansWebApi.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.clans.ClansWebApi.getNewsCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi.membersOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi.membersStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.ClansWebApi.setNewsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Social Features and Communication

### web.web_client_api.clans.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.clans.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.clans.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Security and Validation

### web.web_client_api.clans.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.clans.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.clans.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.clans.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.clans.MutualFriendsFindCriteria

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.clans.MutualFriendsFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.clans.MutualFriendsFindCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.clans.W2CSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.g_clanCache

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.getStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (users)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.clans.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.clans.MutualFriendsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- web.web_client_api.clans.MutualFriendsFindCriteria - **DECLARES_METHOD** -> web.web_client_api.clans.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.invalidate (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.addListener (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getAccountProfile (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.requestUsers (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getClanCommonData (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.stop (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getClanDbID (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.isLoggedOn (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.fini (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.sendRequest (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.login (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.removeListener (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getLimits (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.isAvailable (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getClanDossier (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.resyncLogin (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getWebRequester (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_PROPERTY** -> web.web_client_api.clans.IWebController.isStarted (Runtime property descriptor)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.start (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.init (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.changeState (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getStateID (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.onStateUpdated (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.getAccessTokenData (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.isEnabled (Runtime class dictionary)
- web.web_client_api.clans.IWebController - **DECLARES_METHOD** -> web.web_client_api.clans.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.clans.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.clans - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.clans.ClansWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.membersOnline (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.membersStatus (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.setNewsCounter (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.getNewsCounters (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.clans.ClansWebApi.getClanInfo (Runtime class dictionary)
- web.web_client_api.clans - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- web.web_client_api.clans.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.clans.IClanNotificationController - **DECLARES_METHOD** -> web.web_client_api.clans.IClanNotificationController.getCounters (Runtime class dictionary)
- web.web_client_api.clans.IClanNotificationController - **DECLARES_METHOD** -> web.web_client_api.clans.IClanNotificationController.setCounters (Runtime class dictionary)
- web.web_client_api.clans.IClanNotificationController - **DECLARES_METHOD** -> web.web_client_api.clans.IClanNotificationController.resetCounters (Runtime class dictionary)