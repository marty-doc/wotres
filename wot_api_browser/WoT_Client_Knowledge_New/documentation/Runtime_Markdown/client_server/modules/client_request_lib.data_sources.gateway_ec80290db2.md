# client_request_lib.data_sources.gateway

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/client_request_lib.data_sources.gateway
- **Objects:** 151
- **Updated:** 2026-12-02 10:57:58

## Objects

### client_request_lib.data_sources.gateway

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/client_request_lib/data_sources/gateway.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEFAULT_SINCE_DELAY", 
    "ERROR_MAP", 
    "EXAMPLES", 
    "GatewayDataAccessor", 
    "LOG_ERROR", 
    "SUCCESS_STATUSES", 
    "absolute_import", 
    "base", 
    "base64compat", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "from_iso", 
    "get_error_from_response", 
    "json", 
    "parse", 
    "timedelta", 
    "timestamp_to_datetime", 
    "viewitems", 
    "zlib"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor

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

### client_request_lib.data_sources.gateway.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jwt_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor._apply_converters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, converters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor._get_formatted_language_code

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor._preprocess_callback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v4_fetch_product_list_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v6_get_user_subscriptions3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.buy_storefront_product

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.claim_quest_rewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.data_sources.gateway.GatewayDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.client_promo_log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.complete_survey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.craftmachine_modules_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.delete_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_attribute_by_prefix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_best_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_globalmap_stats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_provinces

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_events_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_balance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_gift_system_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, req_event_ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_hangar_flag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_ingame_tournaments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlement_codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements_v5

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlementsFilter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_leaderboard

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_loadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, client_cache_updated_at, loadout_types)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_mapbox_progression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_event_top

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_leaderboard_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_progression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_settings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_replay_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, replay_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_slot_vehicle_filters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_storefront_products

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_top_replays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_uilogging_session

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_w2gt_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, headers, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_exclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### client_request_lib.data_sources.gateway.GatewayDataAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.join_event

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_event

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_mode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, account_id, spa_token, jwt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.matchmaking_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_clan_supply_quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_find_replay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, jwt_token, replay_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gather_friend_ny_resources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gift_system_gift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, entitlement_code, receiver_id, meta_info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.purchase_progression_stage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, region_number, expected_price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### client_request_lib.data_sources.gateway.GatewayDataAccessor.put_best_friend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, spa_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.gateway.GatewayDataAccessor.request_authorized_survey_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, mapURL)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### client_request_lib.data_sources.gateway.GatewayDataAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.select_mapbox_crewbook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicle_type_filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicles_filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.GatewayDataAccessor.stop_players_matching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, periphery_id, unit_server_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_year_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_clan_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_get_frozen_vehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_settings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_unfreeze_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, playerSpaID, vehicleCD, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.data_sources.gateway.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

time([hour[, minute[, second[, microsecond[, tzinfo]]]]]) --> a time object

All arguments are optional. tzinfo may be None, or an instance of
a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "dst", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "replace", 
    "resolution", 
    "second", 
    "strftime", 
    "tzinfo", 
    "tzname", 
    "utcoffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return string in ISO 8601 format, HH:MM:SS[.mmmmmm][+HH:MM].

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.strftime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

format -> strftime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.dt_time.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.from_iso

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iso_date)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.get_error_from_response

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response_code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### client_request_lib.data_sources.gateway.timedelta

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Difference between two datetime values.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "days", 
    "max", 
    "microseconds", 
    "min", 
    "resolution", 
    "seconds", 
    "total_seconds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.timedelta.total_seconds

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Total seconds in the duration.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.gateway.timedelta"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.timestamp_to_datetime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.gateway.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- client_request_lib.data_sources.gateway.dt_time - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.replace (Runtime class dictionary)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.dst (Runtime class dictionary)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.strftime (Runtime class dictionary)
- client_request_lib.data_sources.gateway.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.dt_time.tzname (Runtime class dictionary)
- client_request_lib.data_sources.gateway.timedelta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.gateway.timedelta - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.timedelta.total_seconds (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.ctime (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.replace (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.utctimetuple (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.utcnow (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.date (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.now (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.dst (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.astimezone (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.strptime (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.fromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.utcfromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.combine (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.timetuple (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.time (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.timetz (Runtime class dictionary)
- client_request_lib.data_sources.gateway.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.datetime.tzname (Runtime class dictionary)
- client_request_lib.data_sources.gateway - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_storefront_products (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_balance (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.craftmachine_modules_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_mode (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v6_get_user_subscriptions3 (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor._preprocess_callback (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.select_mapbox_crewbook (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicles_filter (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_ingame_tournaments (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_restore (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_replay_link (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.purchase_progression_stage (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.put_best_friend (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_supply_quests (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.complete_survey (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_list (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_top_replays (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor._apply_converters (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_w2gt_tips (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_loadouts (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor._get_formatted_language_code (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.post_clan_supply_quests (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_settings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_progress (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_unfreeze_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_event (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_leaderboard_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.matchmaking_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.stop_players_matching (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v4_fetch_product_list_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.claim_quest_rewards (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.request_authorized_survey_url (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gather_friend_ny_resources (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.delete_best_friend (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.buy_storefront_product (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_leaderboard (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_exclude (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_event_top (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.join_event (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicle_type_filter (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_best_replays (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.post_find_replay (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_progression (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.gateway.GatewayDataAccessor.get_slot_vehicle_filters (Runtime class dictionary)
- client_request_lib.data_sources.gateway - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- client_request_lib.data_sources.gateway - **IMPORTS** -> zlib (Runtime module namespace reference)
- client_request_lib.data_sources.gateway - **IMPORTS** -> json (Runtime module namespace reference)
- client_request_lib.data_sources.gateway - **IMPORTS** -> client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.gateway - **IMPORTS** -> client_request_lib.exceptions (Runtime module namespace reference)