# grinch.gui.impl.lobby.post_battle.player_actions_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.lobby.post_battle.player_actions_view
- **Objects:** 171
- **Updated:** 2026-12-02 11:00:30

## Objects

### grinch.gui.impl.lobby.post_battle.player_actions_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IConnectionManager", 
    "IGlobalListener", 
    "IPlatoonController", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "PlayerActionsView", 
    "PrbAction", 
    "SendInvitesCtx", 
    "USER_ACTION_ID", 
    "UsersStorage", 
    "ViewImpl", 
    "_CONTACT_ACTIONS", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "proto_getter", 
    "shared_events", 
    "showSentInviteMessage", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PROTO_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_PlayerActionsView__connectionMgr", 
    "_PlayerActionsView__platoonCtrl", 
    "_PlayerActionsView__userStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canActOnPlayer", 
    "_canSendPlatoonInvite", 
    "_finalize", 
    "_getEvents", 
    "_getUserName", 
    "_isInGrinchPlatoon", 
    "_iterateTeamsPlayers", 
    "_onLoading", 
    "_onUserActionReceived", 
    "_updatePlayersState", 
    "addFriend", 
    "blockPlayer", 
    "canInviteToPlatoon", 
    "inviteToPlatoon", 
    "isBlocked", 
    "isFriend", 
    "onPrbEntitySwitched", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayersListChanged", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "removeFriend", 
    "showPlayerServiceRecord", 
    "unblockPlayer", 
    "writeMessage"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canActOnPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canSendPlatoonInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._isInGrinchPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._iterateTeamsPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._updatePlayersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.blockPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.canInviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.inviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.showPlayerServiceRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.unblockPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.writeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getDatabaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.player_actions_view.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.player_actions_view.showSentInviteMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

## Relationships

- grinch.gui.impl.lobby.post_battle.player_actions_view.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.inviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.canInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canActOnPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerAdded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbEntity (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.writeMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitMembersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._isInGrinchPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.unblockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canSendPlatoonInvite (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.removeFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.showPlayerServiceRecord (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbDispatcher (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getUserName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.addFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._updatePlayersState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.blockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isConnected (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.areaID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.loginName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.disconnect (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.url (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.availableHosts (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.databaseID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isStandalone (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor.get (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getEmptyGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.reduce (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.all (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroupsDict (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getCount (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getServerRevKey (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeTags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.markAsBreaker (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getOpenedGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setOpenedGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setClanMembersList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clearBreakers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isClanMember (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUserGuiType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getCachedData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._setCachedData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.switch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupExists (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addEmptyGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.destroyUI (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInQueue (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.startSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getChannelController (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPermissions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getQueueType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getRequestType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getComment (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter.get (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)