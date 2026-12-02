# gui.platform.products_fetcher.subscriptions.subscription_descriptors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.products_fetcher.subscriptions.subscription_descriptors
- **Objects:** 233
- **Updated:** 2026-12-02 11:14:57

## Objects

### gui.platform.products_fetcher.subscriptions.subscription_descriptors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "IConnectionManager", 
    "IEventsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IWotPlusController", 
    "PrimeGamingDescriptor", 
    "ProductDescriptor", 
    "SubscriptionDescriptor", 
    "SubscriptionTypeEnum", 
    "TYPE_CHECKING", 
    "WotPlusDescriptor", 
    "WotPlusProDescriptor", 
    "WotPlusState", 
    "WotPlusTier", 
    "WotSubscriptionStateEnum", 
    "WotTierEnum", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager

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

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Store and Purchases, Events and Handlers, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, File System and Packages, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** XML and Game Configuration, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, User Interface, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PrimeGamingDescriptor__PRIME_GAMING_FILTER_STR", 
    "_PrimeGamingDescriptor__eventsCache", 
    "_PrimeGamingDescriptor__offersProvider", 
    "_PrimeGamingDescriptor__twitchFilterFunc", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "getPrimeGamingQuest", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getPrimeGamingQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.hasDepotRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isRewardsClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STOREFRONT_NAMESPACE", 
    "_getFromMetadata", 
    "_getFromParams", 
    "_getImageURL", 
    "claimURL", 
    "description", 
    "destroy", 
    "extendData", 
    "isDescriptorFull", 
    "largeImageURL", 
    "mediumImageURL", 
    "metadata", 
    "name", 
    "productCode", 
    "productID", 
    "productUrl", 
    "shortDescription", 
    "smallImageURL"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromMetadata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getImageURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.claimURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.extendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.isDescriptorFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.largeImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.mediumImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.smallImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_connectionMgr", 
    "_getEvents", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.hasDepotRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isRewardsClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EXTERNALSUBSCRIPTION", 
    "WOTPROSUBSCRIPTION", 
    "WOTSUBSCRIPTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SUBSCRIPTION_TYPE_TO_TIER", 
    "_WOT_PLUS_COMMON_STATE_TO_UI", 
    "_WOT_PLUS_TIER_TO_UI", 
    "_wotPlusCtrl", 
    "expirationTime", 
    "state", 
    "tier", 
    "tierForUi", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tierForUi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CORE", 
    "NONE", 
    "PRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

## Relationships

- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **INHERITS** -> gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.state (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tier (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tierForUi (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.stop (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.start (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getPrimeGamingQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getGroups (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.prefetcher (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.questsProgress (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCompensation (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.start (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.waitForSync (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.stop (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.clear (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRentAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getItemAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isStandalone (Runtime class dictionary)