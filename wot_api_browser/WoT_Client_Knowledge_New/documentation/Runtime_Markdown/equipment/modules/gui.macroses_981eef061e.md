# gui.macroses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.macroses
- **Objects:** 110
- **Updated:** 2026-12-02 11:14:34

## Objects

### gui.macroses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/macroses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "IConnectionManager", 
    "ILoginManager", 
    "IMarathonEventsController", 
    "IWebController", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "adisp_async", 
    "adisp_process", 
    "base64compat", 
    "constants", 
    "dependency", 
    "getAreaID", 
    "getAsyncMacroses", 
    "getAuthRealm", 
    "getClanDBID", 
    "getClientLanguage", 
    "getCurrentRealm", 
    "getDatabaseID", 
    "getEncodedLogin", 
    "getLanguageCode", 
    "getMarathonPackage", 
    "getMarathonStylePackage", 
    "getPeripheryID", 
    "getQuotedLogin", 
    "getSyncMacroses", 
    "getTargetURL", 
    "getUnitServerID", 
    "getUrlParams", 
    "getWgniToken", 
    "isSteamClient", 
    "quote_plus"
  ]
}

**Additional Topics:** User Interface

### gui.macroses.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.macroses.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.macroses.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.macroses.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.macroses.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.macroses.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.macroses.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.ILoginManager"
}

**Additional Topics:** User Interface

### gui.macroses.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.macroses.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.macroses.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.macroses.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IWebController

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

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.macroses.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.macroses.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.macroses.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.macroses.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.macroses.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.macroses.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.macroses.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.macroses.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.macroses.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.macroses.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.macroses.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.macroses.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.macroses.addParamsToUrlQuery

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.macroses.getAreaID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getAsyncMacroses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.getAuthRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Security and Validation

### gui.macroses.getClanDBID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.macroses.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text

### gui.macroses.getCurrentRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getEncodedLogin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.macroses.getMarathonPackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### gui.macroses.getMarathonStylePackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, File System and Packages, User Interface, Resources and Configuration

### gui.macroses.getPeripheryID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getQuotedLogin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getSyncMacroses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.getTargetURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getUnitServerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.getUrlParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.getWgniToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.macroses.isSteamClient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.macroses.quote_plus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.macroses.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.writePreferences (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_PROPERTY** -> gui.macroses.ILoginManager.servers (Runtime property descriptor)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.fini (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_PROPERTY** -> gui.macroses.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_PROPERTY** -> gui.macroses.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.init (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.stopWgc (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.getPreference (Runtime class dictionary)
- gui.macroses.ILoginManager - **DECLARES_METHOD** -> gui.macroses.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.macroses.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.invalidate (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.addListener (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getAccountProfile (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.requestUsers (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getClanCommonData (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.stop (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getClanDbID (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.isLoggedOn (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.fini (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.sendRequest (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.login (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.removeListener (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getLimits (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.isAvailable (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getClanDossier (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.resyncLogin (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getWebRequester (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_PROPERTY** -> gui.macroses.IWebController.isStarted (Runtime property descriptor)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.start (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.init (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.changeState (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getStateID (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.onStateUpdated (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.isEnabled (Runtime class dictionary)
- gui.macroses.IWebController - **DECLARES_METHOD** -> gui.macroses.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.macroses.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.isConnected (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.areaID (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.loginName (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.disconnect (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.url (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.databaseID (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.macroses.IConnectionManager - **DECLARES_PROPERTY** -> gui.macroses.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.macroses.IConnectionManager - **DECLARES_METHOD** -> gui.macroses.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.macroses - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.macroses - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.macroses - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.macroses - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.macroses.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.macroses.IMarathonEventsController - **DECLARES_METHOD** -> gui.macroses.IMarathonEventsController.getQuestsData (Runtime class dictionary)