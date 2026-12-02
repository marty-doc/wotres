# gameplay.delegator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gameplay.delegator
- **Objects:** 127
- **Updated:** 2026-12-02 11:00:04

## Objects

### gameplay.delegator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/delegator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseStateObserver", 
    "BigWorld", 
    "BlockingStateMixin", 
    "DisconnectReason", 
    "GameplayLogic", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "ILoginManager", 
    "OneshotStateIdsObserver", 
    "PlayerEventID", 
    "StateMachine", 
    "StringEvent", 
    "absolute_import", 
    "dependency", 
    "listeners"
  ]
}

### gameplay.delegator.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.BlockingStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Blocker", 
    "addEnterBlocker", 
    "addExitBlocker", 
    "blockerClearLifetimeStateID", 
    "clearBlockers", 
    "enterBlockersSatisfied", 
    "exitBlockersSatisfied", 
    "waitEnterBlockersSatisfied", 
    "waitExitBlockersSatisfied"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.BlockingStateMixin._Blocker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.addEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.addExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.blockerClearLifetimeStateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.clearBlockers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.enterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.exitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.waitEnterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.waitExitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.DisconnectReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.GameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_GameplayLogic__adaptor", 
    "_GameplayLogic__machine", 
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "connectionMgr", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "loginMgr", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "skeletons.gameplay.IGameplayLogic"
  ]
}

### gameplay.delegator.GameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.GameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.GameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.GameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.GameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.GameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

### gameplay.delegator.GameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.GameplayLogic"
}

**Additional Topics:** Timers and Scheduling

### gameplay.delegator.IConnectionManager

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

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### gameplay.delegator.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### gameplay.delegator.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering

### gameplay.delegator.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### gameplay.delegator.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### gameplay.delegator.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

### gameplay.delegator.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.IGameplayLogic"
}

**Additional Topics:** Timers and Scheduling

### gameplay.delegator.ILoginManager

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

### gameplay.delegator.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### gameplay.delegator.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

**Additional Topics:** Social Features and Communication

### gameplay.delegator.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

**Additional Topics:** Client-Server Communication

### gameplay.delegator.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.OneshotStateIdsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_tryDisconnect", 
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.OneshotStateIdsObserver._tryDisconnect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.OneshotStateIdsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.OneshotStateIdsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.OneshotStateIdsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.delegator.PlayerEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.delegator.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

**Additional Topics:** Store and Purchases

### gameplay.delegator.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

**Additional Topics:** Timers and Scheduling

### gameplay.delegator.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

**Additional Topics:** Platform and System Integration

### gameplay.delegator.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.delegator.StateMachine"
}

### gameplay.delegator.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers

### gameplay.delegator.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.StringEvent"
}

**Additional Topics:** Events and Handlers

## Relationships

- gameplay.delegator.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.writePreferences (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.getWgcPublication (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_PROPERTY** -> gameplay.delegator.ILoginManager.servers (Runtime property descriptor)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.fini (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_PROPERTY** -> gameplay.delegator.ILoginManager.isWgcSteam (Runtime property descriptor)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_PROPERTY** -> gameplay.delegator.ILoginManager.wgcAvailable (Runtime property descriptor)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.clearPreferences (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.initiateRelogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.init (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.stopWgc (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.getPreference (Runtime class dictionary)
- gameplay.delegator.ILoginManager - **DECLARES_METHOD** -> gameplay.delegator.ILoginManager.initiateLogin (Runtime class dictionary)
- gameplay.delegator.DisconnectReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.GameplayLogic - **INHERITS** -> skeletons.gameplay.IGameplayLogic (Runtime class __bases__)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.addOneshotObserver (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.quitFromGame (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.stop (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.goToLoginByKick (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.goToLoginByError (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.tick (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.postStateEvent (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.removeStateObserver (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.start (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gameplay.delegator.GameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.GameplayLogic.addStateObserver (Runtime class dictionary)
- gameplay.delegator.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.removeState (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.isMachine (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.stop (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__restore (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.connect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__notify (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__exit (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.disconnect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.post (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__select (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.getStateByID (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.addState (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._process (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__collect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.start (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__execute (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.isStateEntered (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__enter (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine.isRunning (Runtime class dictionary)
- gameplay.delegator.StateMachine - **DECLARES_METHOD** -> gameplay.delegator.StateMachine._StateMachine__tick (Runtime class dictionary)
- gameplay.delegator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gameplay.delegator.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.BaseStateObserver - **DECLARES_METHOD** -> gameplay.delegator.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver - **DECLARES_METHOD** -> gameplay.delegator.BaseStateObserver.onExitState (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver - **DECLARES_METHOD** -> gameplay.delegator.BaseStateObserver.isObservingState (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver - **DECLARES_METHOD** -> gameplay.delegator.BaseStateObserver.clear (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver - **DECLARES_METHOD** -> gameplay.delegator.BaseStateObserver.onEnterState (Runtime class dictionary)
- gameplay.delegator - **IMPORTS** -> gameplay.listeners (Runtime module namespace reference)
- gameplay.delegator.BlockingStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.exitBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.addExitBlocker (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.waitEnterBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.waitExitBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_PROPERTY** -> gameplay.delegator.BlockingStateMixin.blockerClearLifetimeStateID (Runtime property descriptor)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin._Blocker (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.addEnterBlocker (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.enterBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.delegator.BlockingStateMixin.clearBlockers (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gameplay.delegator.OneshotStateIdsObserver - **DECLARES_METHOD** -> gameplay.delegator.OneshotStateIdsObserver.onExitState (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver - **DECLARES_METHOD** -> gameplay.delegator.OneshotStateIdsObserver._tryDisconnect (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver - **DECLARES_METHOD** -> gameplay.delegator.OneshotStateIdsObserver.clear (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver - **DECLARES_METHOD** -> gameplay.delegator.OneshotStateIdsObserver.onEnterState (Runtime class dictionary)
- gameplay.delegator.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gameplay.delegator.StringEvent - **DECLARES_PROPERTY** -> gameplay.delegator.StringEvent.token (Runtime property descriptor)
- gameplay.delegator.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.initiateConnection (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.isConnected (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.serverUserName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.setLastLogin (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.connectionMethod (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.isDisconnected (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.areaID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.loginName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.disconnect (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.url (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.lastLoginName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.availableHosts (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.databaseID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gameplay.delegator.IConnectionManager - **DECLARES_PROPERTY** -> gameplay.delegator.IConnectionManager.peripheryID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager - **DECLARES_METHOD** -> gameplay.delegator.IConnectionManager.isStandalone (Runtime class dictionary)
- gameplay.delegator - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gameplay.delegator.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.stop (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.tick (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.start (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic - **DECLARES_METHOD** -> gameplay.delegator.IGameplayLogic.addStateObserver (Runtime class dictionary)