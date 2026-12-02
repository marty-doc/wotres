# gui.wgcg.requests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.wgcg.requests
- **Objects:** 215
- **Updated:** 2026-12-02 11:17:58

## Objects

### gui.wgcg.requests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/requests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AgateRequestHandlers", 
    "BaseExternalBattleUnitRequestHandlers", 
    "BaseRequestHandlers", 
    "ClanRequestHandlers", 
    "ClanSupplyRequestHandlers", 
    "ClientRequestsByIDProcessor", 
    "CraftmachineRequestHandlers", 
    "DEFAULT_COOLDOWN", 
    "ElenRequestHandlers", 
    "FriendServiceRequestHandlers", 
    "GiftSystemRequestHandlers", 
    "HofRequestHandlers", 
    "IngameTournamentHandlers", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "LoadoutsAssistantRequestHandlers", 
    "MapboxRequestHandlers", 
    "PromoScreensRequestHandlers", 
    "REQUEST_SCOPE", 
    "REQUEST_TIMEOUT", 
    "RankRequestHandlers", 
    "RequestCooldownManager", 
    "RequestsController", 
    "Response", 
    "ResponseCodes", 
    "UILoggingRequestHandlers", 
    "UtilsRequestHandlers", 
    "W2gtRequestHandlers", 
    "WebRequestDataType", 
    "WgcgCooldownManager", 
    "WgcgRequestResponse", 
    "WgcgRequester", 
    "WgcgRequestsController", 
    "WotShopRequestHandlers", 
    "clan_fmts", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.AgateRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_AgateRequestHandlers__getInventoryEntitlements", 
    "_AgateRequestHandlers__getInventoryEntitlementsV5", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlementsV5

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.AgateRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BaseExternalBattleUnitRequestHandlers__assign", 
    "_BaseExternalBattleUnitRequestHandlers__battleQueue", 
    "_BaseExternalBattleUnitRequestHandlers__changeOpened", 
    "_BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics", 
    "_BaseExternalBattleUnitRequestHandlers__getFrozenVehicles", 
    "_BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr", 
    "_BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters", 
    "_BaseExternalBattleUnitRequestHandlers__giveLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__joinBattle", 
    "_BaseExternalBattleUnitRequestHandlers__kick", 
    "_BaseExternalBattleUnitRequestHandlers__leave", 
    "_BaseExternalBattleUnitRequestHandlers__leaveMode", 
    "_BaseExternalBattleUnitRequestHandlers__matchmakingInfo", 
    "_BaseExternalBattleUnitRequestHandlers__sendInvite", 
    "_BaseExternalBattleUnitRequestHandlers__setEquipmentCommander", 
    "_BaseExternalBattleUnitRequestHandlers__setPlayerState", 
    "_BaseExternalBattleUnitRequestHandlers__setReserve", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__stopPlayersMatching", 
    "_BaseExternalBattleUnitRequestHandlers__takeLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__unassign", 
    "_BaseExternalBattleUnitRequestHandlers__unfreezeVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__unsetReserve", 
    "_BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase", 
    "connectionMgr", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, Events and Handlers

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.BaseRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseRequestHandlers__login", 
    "_BaseRequestHandlers__logout", 
    "_BaseRequestHandlers__ping", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__login

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__logout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__ping

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.BaseRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ClanRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ClanRequestHandlers__acceptApplication", 
    "_ClanRequestHandlers__acceptInvite", 
    "_ClanRequestHandlers__accountApplications", 
    "_ClanRequestHandlers__createApplications", 
    "_ClanRequestHandlers__createInvites", 
    "_ClanRequestHandlers__declineApplication", 
    "_ClanRequestHandlers__declineInvite", 
    "_ClanRequestHandlers__declineInvites", 
    "_ClanRequestHandlers__doClanRequest", 
    "_ClanRequestHandlers__doFail", 
    "_ClanRequestHandlers__doTotalRequest", 
    "_ClanRequestHandlers__getAccountApplications", 
    "_ClanRequestHandlers__getAccountInvites", 
    "_ClanRequestHandlers__getClanAccounts", 
    "_ClanRequestHandlers__getClanApplications", 
    "_ClanRequestHandlers__getClanFavoriteAttributes", 
    "_ClanRequestHandlers__getClanGlobalMapStats", 
    "_ClanRequestHandlers__getClanInfo", 
    "_ClanRequestHandlers__getClanInvitations", 
    "_ClanRequestHandlers__getClanInvites", 
    "_ClanRequestHandlers__getClanMembers", 
    "_ClanRequestHandlers__getClanMembersRating", 
    "_ClanRequestHandlers__getClanRatings", 
    "_ClanRequestHandlers__getClansInfo", 
    "_ClanRequestHandlers__getGMFronts", 
    "_ClanRequestHandlers__getProvinces", 
    "_ClanRequestHandlers__getRecommendedClans", 
    "_ClanRequestHandlers__getStrongholdEventClanInfo", 
    "_ClanRequestHandlers__getStrongholdEventSettings", 
    "_ClanRequestHandlers__getStrongholdInfo", 
    "_ClanRequestHandlers__searchClans", 
    "_onClansReceived", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__accountApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doClanRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, reason, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanRatings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClansInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getGMFronts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getProvinces

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Equipment and Consumables, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Equipment and Consumables, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__searchClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers._onClansReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clansResponse, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClanSupplyRequestHandlers__claimQuestRewards", 
    "_ClanSupplyRequestHandlers__getProgressionProgress", 
    "_ClanSupplyRequestHandlers__getProgressionSettings", 
    "_ClanSupplyRequestHandlers__getQuests", 
    "_ClanSupplyRequestHandlers__postQuests", 
    "_ClanSupplyRequestHandlers__purchaseProgressionStage", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__claimQuestRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__postQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__purchaseProgressionStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClanSupplyRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.ClientRequestsByIDProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doCall", 
    "_makeResponse", 
    "fini", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.requests.ClientRequestsByIDProcessor._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor"
}

### gui.wgcg.requests.ClientRequestsByIDProcessor._makeResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor"
}

### gui.wgcg.requests.ClientRequestsByIDProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.requests.ClientRequestsByIDProcessor.getSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.requests.CraftmachineRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CraftmachineRequestHandlers__modulesInfo", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.CraftmachineRequestHandlers._CraftmachineRequestHandlers__modulesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.CraftmachineRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.CraftmachineRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.CraftmachineRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ElenRequestHandlers__getEventsData", 
    "_ElenRequestHandlers__getHangarFlag", 
    "_ElenRequestHandlers__getLeaderboard", 
    "_ElenRequestHandlers__getMyEventTop", 
    "_ElenRequestHandlers__getMyLeaderboardPosition", 
    "_ElenRequestHandlers__getPlayerData", 
    "_ElenRequestHandlers__getPlayerProgression", 
    "_ElenRequestHandlers__joinEvent", 
    "_ElenRequestHandlers__leaveEvent", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyEventTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyLeaderboardPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ElenRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FriendServiceRequestHandlers__deleteBestFriend", 
    "_FriendServiceRequestHandlers__gatherFriendResources", 
    "_FriendServiceRequestHandlers__getFriendBalance", 
    "_FriendServiceRequestHandlers__getFriendList", 
    "_FriendServiceRequestHandlers__putBestFriend", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__gatherFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__putBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.FriendServiceRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.GiftSystemRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GiftSystemRequestHandlers__getGiftSystemState", 
    "_GiftSystemRequestHandlers__postGiftSystemGift", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__getGiftSystemState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__postGiftSystemGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.GiftSystemRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.HofRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_HofRequestHandlers__hofUserExclude", 
    "_HofRequestHandlers__hofUserInfo", 
    "_HofRequestHandlers__hofUserRestore", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserExclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.HofRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.IngameTournamentHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_IngameTournamentHandlers__getTournamentData", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.IngameTournamentHandlers._IngameTournamentHandlers__getTournamentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.IngameTournamentHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.IngameTournamentHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.IngameTournamentHandlers"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.wgcg.requests.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_LoadoutsAssistantRequestHandlers__getLoadouts", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.LoadoutsAssistantRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.LoadoutsAssistantRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.MapboxRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxRequestHandlers__completeSurvey", 
    "_MapboxRequestHandlers__getMapboxProgression", 
    "_MapboxRequestHandlers__requestAuthorizedSurveyURL", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__completeSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__getMapboxProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__requestAuthorizedSurveyURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.MapboxRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PromoScreensRequestHandlers__getTeaser", 
    "_PromoScreensRequestHandlers__getUnreadCount", 
    "_PromoScreensRequestHandlers__sendActionLog", 
    "_PromoScreensRequestHandlers__sendShownTeaser", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getTeaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendActionLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendShownTeaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.PromoScreensRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.wgcg.requests.REQUEST_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.wgcg.requests.RankRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RankRequestHandlers__getRankedPosition", 
    "_RankRequestHandlers__getRankedYearPosition", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedYearPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.RankRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.getCommonCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.getCoolDownMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.requests.RequestCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.requests.RequestCooldownManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestCooldownManager.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.wgcg.requests.RequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_RequestsController__callbackWrapper", 
    "_RequestsController__clearDelayedRequest", 
    "_RequestsController__clearWaiters", 
    "_RequestsController__doNextRequest", 
    "_RequestsController__doRequestError", 
    "_RequestsController__loadDelayedRequest", 
    "_RequestsController__onTimeout", 
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "getCooldownTime", 
    "hasHandler", 
    "isInCooldown", 
    "isProcessing", 
    "request", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__callbackWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, cooldown, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.RequestsController._RequestsController__clearDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__clearWaiters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__doNextRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__doRequestError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__loadDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, ctx, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._RequestsController__onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cb, requestType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.RequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.hasHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.RequestsController.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.RequestsController.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.requests.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.UILoggingRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_UILoggingRequestHandlers__getSession", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.wgcg.requests.UILoggingRequestHandlers._UILoggingRequestHandlers__getSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UILoggingRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.wgcg.requests.UILoggingRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UILoggingRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.wgcg.requests.UtilsRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_UtilsRequestHandlers__fetchProductList", 
    "_UtilsRequestHandlers__getAccountAttributeByPrefix", 
    "_UtilsRequestHandlers__getUserSubscriptions", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__fetchProductList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getAccountAttributeByPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getUserSubscriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.UtilsRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.W2gtRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2gtRequestHandlers__getTips", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.W2gtRequestHandlers._W2gtRequestHandlers__getTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.W2gtRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.W2gtRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.W2gtRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.WebRequestDataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "adjust", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.clone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.getDataByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.getHeaderByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestResponse.mergeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "doRequestEx"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequester._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequester._getSenderMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequester.doRequestEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.requests.WgcgRequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WgcgRequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.requests.WotShopRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_WotShopRequestHandlers__buyStorefrontProduct", 
    "_WotShopRequestHandlers__getStorefrontProducts", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__buyStorefrontProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers"
}

**Additional Topics:** Store and Purchases

### gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__getStorefrontProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers"
}

**Additional Topics:** Store and Purchases

### gui.wgcg.requests.WotShopRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.wgcg.requests.CraftmachineRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.CraftmachineRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.CraftmachineRequestHandlers._CraftmachineRequestHandlers__modulesInfo (Runtime class dictionary)
- gui.wgcg.requests.CraftmachineRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.CraftmachineRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequestResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getQuests (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__postQuests (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionProgress (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionSettings (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__claimQuestRewards (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__purchaseProgressionStage (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.MapboxRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.MapboxRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__completeSurvey (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__getMapboxProgression (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__requestAuthorizedSurveyURL (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.reset (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.validate (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.process (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestsController.fini (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.requests.UILoggingRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.UILoggingRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UILoggingRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.UILoggingRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UILoggingRequestHandlers._UILoggingRequestHandlers__getSession (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.HofRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.HofRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserExclude (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserRestore (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserInfo (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.hasHandler (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.fini (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.isProcessing (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.stopProcessing (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.isInCooldown (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController.request (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.wgcg.requests.RequestsController - **DECLARES_METHOD** -> gui.wgcg.requests.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.wgcg.requests.IngameTournamentHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.IngameTournamentHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.IngameTournamentHandlers._IngameTournamentHandlers__getTournamentData (Runtime class dictionary)
- gui.wgcg.requests.IngameTournamentHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.IngameTournamentHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.W2gtRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.W2gtRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.W2gtRequestHandlers._W2gtRequestHandlers__getTips (Runtime class dictionary)
- gui.wgcg.requests.W2gtRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.W2gtRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.WotShopRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__buyStorefrontProduct (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.WotShopRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__getStorefrontProducts (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.UtilsRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__fetchProductList (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UtilsRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getUserSubscriptions (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getAccountAttributeByPrefix (Runtime class dictionary)
- gui.wgcg.requests.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.BaseRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__ping (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__login (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__logout (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.requests.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.wgcg.requests.ClientRequestsByIDProcessor.fini (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.wgcg.requests.ClientRequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.wgcg.requests.ClientRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.wgcg.requests.ClientRequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.wgcg.requests.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.LoadoutsAssistantRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.PromoScreensRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendShownTeaser (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendActionLog (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getUnreadCount (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getTeaser (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.PromoScreensRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.AgateRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.AgateRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlementsV5 (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlements (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.GiftSystemRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__getGiftSystemState (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.GiftSystemRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__postGiftSystemGift (Runtime class dictionary)
- gui.wgcg.requests - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.wgcg.requests.ClanRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getProvinces (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__accountApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanRatings (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClansInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._onClansReceived (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doFail (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doClanRequest (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getGMFronts (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__searchClans (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineApplication (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptApplication (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptInvite (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvite (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembers (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.RankRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedYearPosition (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.RankRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedPosition (Runtime class dictionary)
- gui.wgcg.requests - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.wgcg.requests.WgcgCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.wgcg.requests.WgcgCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgCooldownManager.adjust (Runtime class dictionary)
- gui.wgcg.requests.WgcgCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.wgcg.requests.WgcgCooldownManager - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgCooldownManager.lookupName (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequester._doCall (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequester._getSenderMethod (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.requests.WgcgRequester.doRequestEx (Runtime class dictionary)
- gui.wgcg.requests.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.isSuccess (Runtime class dictionary)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.getExtraCode (Runtime class dictionary)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.getTxtString (Runtime class dictionary)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.getCode (Runtime class dictionary)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.getHeaders (Runtime class dictionary)
- gui.wgcg.requests.Response - **DECLARES_METHOD** -> gui.wgcg.requests.Response.getData (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendBalance (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__gatherFriendResources (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__deleteBestFriend (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__putBestFriend (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendList (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getLeaderboard (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyEventTop (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyLeaderboardPosition (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerProgression (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__joinEvent (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerData (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getHangarFlag (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__leaveEvent (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getEventsData (Runtime class dictionary)