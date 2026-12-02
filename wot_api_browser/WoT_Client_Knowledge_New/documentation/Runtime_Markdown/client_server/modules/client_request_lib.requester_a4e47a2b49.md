# client_request_lib.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/client_request_lib.requester
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:58

## Objects

### client_request_lib.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/client_request_lib/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AgateAccessor", 
    "BaseAccessor", 
    "BigWorld", 
    "BigworldCallbackMutator", 
    "ClanSupplyAccessor", 
    "ClansAccessor", 
    "CrafmachineAccessor", 
    "ExporterAccessor", 
    "FakeDataAccessor", 
    "FriendsAccessor", 
    "GatewayDataAccessor", 
    "GiftSystemAccessor", 
    "GmAccessor", 
    "IngameTournamentsAccessor", 
    "LoadoutsAssistantAccessor", 
    "MapboxAccessor", 
    "PromoScreensAccessor", 
    "RatingAccessor", 
    "RblbAccessor", 
    "RequestDescriptor", 
    "Requester", 
    "ServerReplaysAccessor", 
    "SpaAccessor", 
    "StagingDataAccessor", 
    "StrongholdsAccessor", 
    "UILoggingAccessor", 
    "W2gtAccessor", 
    "WGElenAccessor", 
    "WgrmsAccessor", 
    "WgshAccessor", 
    "WotShopAccessor", 
    "_in_bigworld", 
    "absolute_import", 
    "bigworld_callback_wrapper", 
    "bigworld_wrapped", 
    "iteritems", 
    "with_metaclass", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.AgateAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "agate_v4_fetch_product_list_state", 
    "agate_v6_get_user_subscriptions3", 
    "get_inventory_entitlements", 
    "get_inventory_entitlements_v5"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.AgateAccessor.agate_v4_fetch_product_list_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.AgateAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.requester.AgateAccessor.agate_v6_get_user_subscriptions3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.AgateAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.AgateAccessor.get_inventory_entitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.AgateAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.AgateAccessor.get_inventory_entitlements_v5

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.AgateAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.BaseAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.BigworldCallbackMutator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### client_request_lib.requester.ClanSupplyAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "claim_quest_rewards", 
    "get_clan_supply_quests", 
    "get_progression_progress", 
    "get_progression_settings", 
    "post_clan_supply_quests", 
    "purchase_progression_stage"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClanSupplyAccessor.claim_quest_rewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.ClanSupplyAccessor.get_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClanSupplyAccessor.get_progression_progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.ClanSupplyAccessor.get_progression_settings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.ClanSupplyAccessor.post_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClanSupplyAccessor.purchase_progression_stage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClanSupplyAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.ClansAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "APPLICATION_STATUSES", 
    "INVITE_STATUSES", 
    "accept_application", 
    "accept_invite", 
    "bulk_decline_invites", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clans_info", 
    "get_recommended_clans", 
    "search_clans"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.APPLICATION_STATUSES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.INVITE_STATUSES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.ClansAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.ClansAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ClansAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ClansAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.CrafmachineAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "craftmachine_modules_info"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.CrafmachineAccessor.craftmachine_modules_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.CrafmachineAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ExporterAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_accounts_info"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ExporterAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ExporterAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_compare_keys", 
    "_filter_data", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "assign_player", 
    "bulk_decline_invites", 
    "clan_statistics", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_attribute_by_prefix", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
    "get_alive_status", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_globalmap_stats", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clan_provinces", 
    "get_clans_info", 
    "get_clans_ratings", 
    "get_events_data", 
    "get_fronts_info", 
    "get_gift_system_state", 
    "get_hangar_flag", 
    "get_inventory_entitlements", 
    "get_inventory_entitlements_v5", 
    "get_mapbox_progression", 
    "get_recommended_clans", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_uilogging_session", 
    "get_unread_count", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_equipment_commander", 
    "give_leadership", 
    "invite_players", 
    "join_room", 
    "kick_player", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "post_gift_system_gift", 
    "requests_before_logout", 
    "search_clans", 
    "send_teaser", 
    "set_data", 
    "set_open", 
    "set_readiness", 
    "set_vehicle", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_season_statistics"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor._compare_keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, example, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FakeDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FakeDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FakeDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.FakeDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FakeDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_gift_system_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.FakeDataAccessor.get_hangar_flag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_inventory_entitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.give_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.post_gift_system_gift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.FakeDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FakeDataAccessor.user_season_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.FriendsAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "delete_best_friend", 
    "get_friend_balance", 
    "get_friend_list", 
    "post_gather_friend_ny_resources", 
    "put_best_friend"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FriendsAccessor.delete_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FriendsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FriendsAccessor.get_friend_balance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FriendsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FriendsAccessor.get_friend_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FriendsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FriendsAccessor.post_gather_friend_ny_resources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FriendsAccessor"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.FriendsAccessor.put_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.FriendsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 124, 
  "attribute_names": [
    "_GatewayDataAccessor__prepare_jwt_header", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_apply_converters", 
    "_get_formatted_language_code", 
    "_preprocess_callback", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "agate_v4_fetch_product_list_state", 
    "agate_v6_get_user_subscriptions3", 
    "assign_player", 
    "bulk_decline_invites", 
    "buy_storefront_product", 
    "claim_quest_rewards", 
    "clan_statistics", 
    "client_promo_log", 
    "complete_survey", 
    "craftmachine_modules_info", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "delete_best_friend", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_attribute_by_prefix", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
    "get_alive_status", 
    "get_best_replays", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_globalmap_stats", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clan_provinces", 
    "get_clan_supply_quests", 
    "get_clans_info", 
    "get_clans_ratings", 
    "get_events_data", 
    "get_friend_balance", 
    "get_friend_list", 
    "get_fronts_info", 
    "get_gift_system_state", 
    "get_hangar_flag", 
    "get_ingame_tournaments", 
    "get_inventory_entitlements", 
    "get_inventory_entitlements_v5", 
    "get_leaderboard", 
    "get_loadouts", 
    "get_mapbox_progression", 
    "get_my_event_top", 
    "get_my_leaderboard_position", 
    "get_player_data", 
    "get_player_progression", 
    "get_progression_progress", 
    "get_progression_settings", 
    "get_recommended_clans", 
    "get_replay_link", 
    "get_slot_vehicle_filters", 
    "get_storefront_products", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_top_replays", 
    "get_uilogging_session", 
    "get_unread_count", 
    "get_w2gt_tips", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_leadership", 
    "hof_user_exclude", 
    "hof_user_info", 
    "hof_user_restore", 
    "invite_players", 
    "join_event", 
    "join_room", 
    "kick_player", 
    "leave_event", 
    "leave_mode", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "matchmaking_info", 
    "post_clan_supply_quests", 
    "post_find_replay", 
    "post_gather_friend_ny_resources", 
    "post_gift_system_gift", 
    "purchase_progression_stage", 
    "put_best_friend", 
    "request_authorized_survey_url", 
    "search_clans", 
    "select_mapbox_crewbook", 
    "send_teaser", 
    "set_equipment_commander", 
    "set_open", 
    "set_readiness", 
    "set_slot_vehicle_type_filter", 
    "set_slot_vehicles_filter", 
    "set_vehicle", 
    "stop_players_matching", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_ranked_position", 
    "user_ranked_year_position", 
    "wgsh_event_clan_info", 
    "wgsh_event_get_frozen_vehicles", 
    "wgsh_event_settings", 
    "wgsh_event_unfreeze_vehicle"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jwt_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor._apply_converters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, converters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor._get_formatted_language_code

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor._preprocess_callback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

### client_request_lib.requester.GatewayDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.agate_v4_fetch_product_list_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.requester.GatewayDataAccessor.agate_v6_get_user_subscriptions3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.buy_storefront_product

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.claim_quest_rewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.GatewayDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.client_promo_log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.complete_survey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.craftmachine_modules_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.delete_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_account_attribute_by_prefix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.GatewayDataAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_best_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.requester.GatewayDataAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.GatewayDataAccessor.get_clan_globalmap_stats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clan_provinces

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_events_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_friend_balance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_friend_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_gift_system_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, req_event_ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.GatewayDataAccessor.get_hangar_flag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_ingame_tournaments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_inventory_entitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlement_codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_inventory_entitlements_v5

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlementsFilter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_leaderboard

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_loadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, client_cache_updated_at, loadout_types)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_mapbox_progression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.GatewayDataAccessor.get_my_event_top

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_my_leaderboard_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_player_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_player_progression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.GatewayDataAccessor.get_progression_progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.GatewayDataAccessor.get_progression_settings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### client_request_lib.requester.GatewayDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_replay_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, replay_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.requester.GatewayDataAccessor.get_slot_vehicle_filters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.GatewayDataAccessor.get_storefront_products

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_strongholds_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_strongholds_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_top_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.requester.GatewayDataAccessor.get_uilogging_session

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_w2gt_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, headers, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.hof_user_exclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.hof_user_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.hof_user_restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.requester.GatewayDataAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.join_event

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.leave_event

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.leave_mode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, account_id, spa_token, jwt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.matchmaking_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.post_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.post_find_replay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, replay_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.requester.GatewayDataAccessor.post_gather_friend_ny_resources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.post_gift_system_gift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlement_code, receiver_id, meta_info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.GatewayDataAccessor.purchase_progression_stage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, region_number, expected_price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### client_request_lib.requester.GatewayDataAccessor.put_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.GatewayDataAccessor.request_authorized_survey_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, mapURL)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### client_request_lib.requester.GatewayDataAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.select_mapbox_crewbook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.set_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.set_slot_vehicle_type_filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.GatewayDataAccessor.set_slot_vehicles_filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.GatewayDataAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.GatewayDataAccessor.stop_players_matching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, periphery_id, unit_server_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.user_ranked_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.user_ranked_year_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.wgsh_event_clan_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.GatewayDataAccessor.wgsh_event_get_frozen_vehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.requester.GatewayDataAccessor.wgsh_event_settings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### client_request_lib.requester.GatewayDataAccessor.wgsh_event_unfreeze_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, playerSpaID, vehicleCD, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.requester.GiftSystemAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "get_gift_system_state", 
    "post_gift_system_gift"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.GiftSystemAccessor.get_gift_system_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GiftSystemAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.GiftSystemAccessor.post_gift_system_gift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GiftSystemAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.requester.GmAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "get_fronts_info", 
    "get_provinces", 
    "get_statistics"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GmAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GmAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GmAccessor.get_provinces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GmAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.GmAccessor.get_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.GmAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.IngameTournamentsAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_ingame_tournament"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.IngameTournamentsAccessor.get_ingame_tournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.IngameTournamentsAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.LoadoutsAssistantAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_loadouts"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.LoadoutsAssistantAccessor.get_loadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.LoadoutsAssistantAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.MapboxAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "complete_survey", 
    "get_mapbox_progression", 
    "request_authorized_survey_url", 
    "select_mapbox_crewbook"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.MapboxAccessor.complete_survey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.MapboxAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.MapboxAccessor.get_mapbox_progression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.MapboxAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.MapboxAccessor.request_authorized_survey_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.MapboxAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### client_request_lib.requester.MapboxAccessor.select_mapbox_crewbook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.MapboxAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.PromoScreensAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "client_promo_log", 
    "get_teaser", 
    "get_unread_count", 
    "send_teaser"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.requester.PromoScreensAccessor.client_promo_log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.PromoScreensAccessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.requester.PromoScreensAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.PromoScreensAccessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.requester.PromoScreensAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.PromoScreensAccessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.requester.PromoScreensAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.PromoScreensAccessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.requester.RatingAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_clans_ratings"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.RatingAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.RatingAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.RblbAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "user_ranked_position", 
    "user_ranked_year_position"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.RblbAccessor.user_ranked_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.RblbAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.RblbAccessor.user_ranked_year_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.RblbAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.RequestDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, XML and Game Configuration

### client_request_lib.requester.Requester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "agate", 
    "available_data_sources", 
    "clan_supply", 
    "clans", 
    "craftmachine", 
    "create_requester", 
    "exporter", 
    "friends", 
    "get_alive_status", 
    "gifts", 
    "global_map", 
    "loadouts_assistant", 
    "login", 
    "logout", 
    "mapbox", 
    "promo_screens", 
    "ratings", 
    "rblb", 
    "server_replays", 
    "spa", 
    "strongholds", 
    "tournaments", 
    "uilogging", 
    "w2gt", 
    "wgelen", 
    "wgrms", 
    "wgsh", 
    "wot_shop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.Requester.create_requester

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.Requester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.Requester.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.Requester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.Requester.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.Requester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.Requester.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.Requester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.ServerReplaysAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "get_best_replays", 
    "get_replay_link", 
    "get_top_replays", 
    "post_find_replay"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

### client_request_lib.requester.ServerReplaysAccessor.get_best_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ServerReplaysAccessor"
}

### client_request_lib.requester.ServerReplaysAccessor.get_replay_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ServerReplaysAccessor"
}

### client_request_lib.requester.ServerReplaysAccessor.get_top_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ServerReplaysAccessor"
}

### client_request_lib.requester.ServerReplaysAccessor.post_find_replay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.ServerReplaysAccessor"
}

### client_request_lib.requester.SpaAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "get_account_attribute_by_prefix", 
    "get_accounts_names"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.SpaAccessor.get_account_attribute_by_prefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.SpaAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.SpaAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.SpaAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_pack_promo_params", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "assign_player", 
    "bulk_decline_invites", 
    "clan_statistics", 
    "client_promo_log", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
    "get_alive_status", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_globalmap_stats", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clan_provinces", 
    "get_clans_info", 
    "get_clans_ratings", 
    "get_fronts_info", 
    "get_recommended_clans", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_unread_count", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_leadership", 
    "invite_players", 
    "join_room", 
    "kick_player", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "requests_before_logout", 
    "search_clans", 
    "send_teaser", 
    "set_equipment_commander", 
    "set_open", 
    "set_readiness", 
    "set_vehicle", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_ranked_position", 
    "user_ranked_year_position", 
    "wgsh_event_clan_info", 
    "wgsh_event_get_frozen_vehicles", 
    "wgsh_event_settings"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor._pack_promo_params

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.client_promo_log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.requester.StagingDataAccessor.get_clan_globalmap_stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clan_provinces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_strongholds_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_strongholds_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.StagingDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, account_id, spa_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.set_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.StagingDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.user_ranked_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.user_ranked_year_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.wgsh_event_clan_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.StagingDataAccessor.wgsh_event_get_frozen_vehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.requester.StagingDataAccessor.wgsh_event_settings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### client_request_lib.requester.UILoggingAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_uilogging_session"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.requester.UILoggingAccessor.get_uilogging_session

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.UILoggingAccessor"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.requester.W2gtAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get_w2gt_tips"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.W2gtAccessor.get_w2gt_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.W2gtAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WGElenAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "get_events_data", 
    "get_hangar_flag", 
    "get_leaderboard", 
    "get_my_event_top", 
    "get_my_leaderboard_position", 
    "get_player_data", 
    "get_player_progression", 
    "join_event", 
    "leave_event"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_events_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_hangar_flag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_leaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_my_event_top

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_my_leaderboard_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_player_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.get_player_progression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.requester.WGElenAccessor.join_event

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.WGElenAccessor.leave_event

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WGElenAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.WgrmsAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "hof_user_exclude", 
    "hof_user_info", 
    "hof_user_restore"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgrmsAccessor.hof_user_exclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgrmsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgrmsAccessor.hof_user_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgrmsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgrmsAccessor.hof_user_restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgrmsAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.requester.WgshAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "account_statistics", 
    "assign_player", 
    "clan_statistics", 
    "event_unfreeze_vehicle", 
    "get_event_clan_info", 
    "get_event_frozen_vehicles", 
    "get_event_settings", 
    "get_slot_vehicle_filters", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_leadership", 
    "invite_players", 
    "join_room", 
    "kick_player", 
    "leave_mode", 
    "leave_room", 
    "lock_reserve", 
    "matchmaking_info", 
    "set_equipment_commander", 
    "set_open", 
    "set_readiness", 
    "set_slot_vehicle_type_filter", 
    "set_slot_vehicles_filter", 
    "set_vehicle", 
    "stop_players_matching", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.event_unfreeze_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.get_event_clan_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.requester.WgshAccessor.get_event_frozen_vehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.get_event_settings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### client_request_lib.requester.WgshAccessor.get_slot_vehicle_filters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.requester.WgshAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.leave_mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.matchmaking_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### client_request_lib.requester.WgshAccessor.set_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.requester.WgshAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.set_slot_vehicle_type_filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.set_slot_vehicles_filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.requester.WgshAccessor.stop_players_matching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WgshAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WgshAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.WotShopAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buy_storefront_product", 
    "get_storefront_products"
  ], 
  "bases": [
    "client_request_lib.requester.BaseAccessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.requester.WotShopAccessor.buy_storefront_product

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WotShopAccessor"
}

**Additional Topics:** Store and Purchases

### client_request_lib.requester.WotShopAccessor.get_storefront_products

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.requester.WotShopAccessor"
}

**Additional Topics:** Store and Purchases

### client_request_lib.requester._in_bigworld

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.bigworld_callback_wrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### client_request_lib.requester.bigworld_wrapped

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.requester.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model

### client_request_lib.requester.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- client_request_lib.requester.UILoggingAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.UILoggingAccessor - **DECLARES_METHOD** -> client_request_lib.requester.UILoggingAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.requester.BaseAccessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.requester.WGElenAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_my_event_top (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.join_event (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.leave_event (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_player_data (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_leaderboard (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_my_leaderboard_position (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.requester.WGElenAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WGElenAccessor.get_player_progression (Runtime class dictionary)
- client_request_lib.requester.IngameTournamentsAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.IngameTournamentsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.IngameTournamentsAccessor.get_ingame_tournament (Runtime class dictionary)
- client_request_lib.requester.WotShopAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.WotShopAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WotShopAccessor.get_storefront_products (Runtime class dictionary)
- client_request_lib.requester.WotShopAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WotShopAccessor.buy_storefront_product (Runtime class dictionary)
- client_request_lib.requester.AgateAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.AgateAccessor - **DECLARES_METHOD** -> client_request_lib.requester.AgateAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.requester.AgateAccessor - **DECLARES_METHOD** -> client_request_lib.requester.AgateAccessor.agate_v4_fetch_product_list_state (Runtime class dictionary)
- client_request_lib.requester.AgateAccessor - **DECLARES_METHOD** -> client_request_lib.requester.AgateAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.requester.AgateAccessor - **DECLARES_METHOD** -> client_request_lib.requester.AgateAccessor.agate_v6_get_user_subscriptions3 (Runtime class dictionary)
- client_request_lib.requester.RatingAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.RatingAccessor - **DECLARES_METHOD** -> client_request_lib.requester.RatingAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.requester.LoadoutsAssistantAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.LoadoutsAssistantAccessor - **DECLARES_METHOD** -> client_request_lib.requester.LoadoutsAssistantAccessor.get_loadouts (Runtime class dictionary)
- client_request_lib.requester.W2gtAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.W2gtAccessor - **DECLARES_METHOD** -> client_request_lib.requester.W2gtAccessor.get_w2gt_tips (Runtime class dictionary)
- client_request_lib.requester.BigworldCallbackMutator - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- client_request_lib.requester.GmAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.GmAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GmAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.requester.GmAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GmAccessor.get_provinces (Runtime class dictionary)
- client_request_lib.requester.GmAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GmAccessor.get_statistics (Runtime class dictionary)
- client_request_lib.requester.ServerReplaysAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.ServerReplaysAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ServerReplaysAccessor.get_best_replays (Runtime class dictionary)
- client_request_lib.requester.ServerReplaysAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ServerReplaysAccessor.get_replay_link (Runtime class dictionary)
- client_request_lib.requester.ServerReplaysAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ServerReplaysAccessor.post_find_replay (Runtime class dictionary)
- client_request_lib.requester.ServerReplaysAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ServerReplaysAccessor.get_top_replays (Runtime class dictionary)
- client_request_lib.requester.CrafmachineAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.CrafmachineAccessor - **DECLARES_METHOD** -> client_request_lib.requester.CrafmachineAccessor.craftmachine_modules_info (Runtime class dictionary)
- client_request_lib.requester.SpaAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.SpaAccessor - **DECLARES_METHOD** -> client_request_lib.requester.SpaAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.requester.SpaAccessor - **DECLARES_METHOD** -> client_request_lib.requester.SpaAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_slot_vehicles_filter (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_event_settings (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.kick_player (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_open (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.invite_players (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.matchmaking_info (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.join_room (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_slot_vehicle_filters (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_event_frozen_vehicles (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.event_unfreeze_vehicle (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.stop_players_matching (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.leave_room (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_event_clan_info (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.set_slot_vehicle_type_filter (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.leave_mode (Runtime class dictionary)
- client_request_lib.requester.WgshAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgshAccessor.assign_player (Runtime class dictionary)
- client_request_lib.requester.MapboxAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.MapboxAccessor - **DECLARES_METHOD** -> client_request_lib.requester.MapboxAccessor.select_mapbox_crewbook (Runtime class dictionary)
- client_request_lib.requester.MapboxAccessor - **DECLARES_METHOD** -> client_request_lib.requester.MapboxAccessor.complete_survey (Runtime class dictionary)
- client_request_lib.requester.MapboxAccessor - **DECLARES_METHOD** -> client_request_lib.requester.MapboxAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.requester.MapboxAccessor - **DECLARES_METHOD** -> client_request_lib.requester.MapboxAccessor.request_authorized_survey_url (Runtime class dictionary)
- client_request_lib.requester.Requester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.requester.Requester - **DECLARES_METHOD** -> client_request_lib.requester.Requester.create_requester (Runtime class dictionary)
- client_request_lib.requester.Requester - **DECLARES_METHOD** -> client_request_lib.requester.Requester.logout (Runtime class dictionary)
- client_request_lib.requester.Requester - **DECLARES_METHOD** -> client_request_lib.requester.Requester.get_alive_status (Runtime class dictionary)
- client_request_lib.requester.Requester - **DECLARES_METHOD** -> client_request_lib.requester.Requester.login (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_storefront_products (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_friend_balance (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.craftmachine_modules_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_player_data (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.leave_mode (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.agate_v6_get_user_subscriptions3 (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor._preprocess_callback (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.select_mapbox_crewbook (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_slot_vehicles_filter (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_ingame_tournaments (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.hof_user_restore (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_replay_link (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.purchase_progression_stage (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.put_best_friend (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_supply_quests (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.complete_survey (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.hof_user_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_friend_list (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_top_replays (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor._apply_converters (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_w2gt_tips (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_loadouts (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor._get_formatted_language_code (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.post_clan_supply_quests (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_progression_settings (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_progression_progress (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.wgsh_event_unfreeze_vehicle (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.leave_event (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_my_leaderboard_position (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.matchmaking_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.stop_players_matching (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.agate_v4_fetch_product_list_state (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.claim_quest_rewards (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.request_authorized_survey_url (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.post_gather_friend_ny_resources (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.delete_best_friend (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.buy_storefront_product (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_leaderboard (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.hof_user_exclude (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_my_event_top (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.join_event (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.logout (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.set_slot_vehicle_type_filter (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_best_replays (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.post_find_replay (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_player_progression (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.login (Runtime class dictionary)
- client_request_lib.requester.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GatewayDataAccessor.get_slot_vehicle_filters (Runtime class dictionary)
- client_request_lib.requester.RequestDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.requester.ClanSupplyAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.get_clan_supply_quests (Runtime class dictionary)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.post_clan_supply_quests (Runtime class dictionary)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.get_progression_settings (Runtime class dictionary)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.claim_quest_rewards (Runtime class dictionary)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.purchase_progression_stage (Runtime class dictionary)
- client_request_lib.requester.ClanSupplyAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClanSupplyAccessor.get_progression_progress (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor._pack_promo_params (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.logout (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.requester.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StagingDataAccessor.login (Runtime class dictionary)
- client_request_lib.requester.FriendsAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.FriendsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FriendsAccessor.put_best_friend (Runtime class dictionary)
- client_request_lib.requester.FriendsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FriendsAccessor.post_gather_friend_ny_resources (Runtime class dictionary)
- client_request_lib.requester.FriendsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FriendsAccessor.delete_best_friend (Runtime class dictionary)
- client_request_lib.requester.FriendsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FriendsAccessor.get_friend_balance (Runtime class dictionary)
- client_request_lib.requester.FriendsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FriendsAccessor.get_friend_list (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.create_invites (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.create_applications (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.APPLICATION_STATUSES (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.INVITE_STATUSES (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.accept_application (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.search_clans (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.decline_application (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.requester.ClansAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ClansAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.requester.ExporterAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.ExporterAccessor - **DECLARES_METHOD** -> client_request_lib.requester.ExporterAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.requester.RblbAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.RblbAccessor - **DECLARES_METHOD** -> client_request_lib.requester.RblbAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.requester.RblbAccessor - **DECLARES_METHOD** -> client_request_lib.requester.RblbAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.requester.GiftSystemAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.GiftSystemAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GiftSystemAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.requester.GiftSystemAccessor - **DECLARES_METHOD** -> client_request_lib.requester.GiftSystemAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.requester.PromoScreensAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.PromoScreensAccessor - **DECLARES_METHOD** -> client_request_lib.requester.PromoScreensAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.requester.PromoScreensAccessor - **DECLARES_METHOD** -> client_request_lib.requester.PromoScreensAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.requester.PromoScreensAccessor - **DECLARES_METHOD** -> client_request_lib.requester.PromoScreensAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.requester.PromoScreensAccessor - **DECLARES_METHOD** -> client_request_lib.requester.PromoScreensAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.requester.WgrmsAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.WgrmsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgrmsAccessor.hof_user_restore (Runtime class dictionary)
- client_request_lib.requester.WgrmsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgrmsAccessor.hof_user_info (Runtime class dictionary)
- client_request_lib.requester.WgrmsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.WgrmsAccessor.hof_user_exclude (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.user_season_statistics (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor._compare_keys (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.give_equipment_commander (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor._filter_data (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.set_data (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.logout (Runtime class dictionary)
- client_request_lib.requester.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.requester.FakeDataAccessor.login (Runtime class dictionary)
- client_request_lib.requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- client_request_lib.requester.StrongholdsAccessor - **INHERITS** -> client_request_lib.requester.BaseAccessor (Runtime class __bases__)
- client_request_lib.requester.StrongholdsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StrongholdsAccessor.get_info (Runtime class dictionary)
- client_request_lib.requester.StrongholdsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StrongholdsAccessor.get_state (Runtime class dictionary)
- client_request_lib.requester.StrongholdsAccessor - **DECLARES_METHOD** -> client_request_lib.requester.StrongholdsAccessor.get_statistics (Runtime class dictionary)