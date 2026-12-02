# client_request_lib.data_sources.staging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/client_request_lib.data_sources.staging
- **Objects:** 109
- **Updated:** 2026-12-02 10:57:58

## Objects

### client_request_lib.data_sources.staging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/client_request_lib/data_sources/staging.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ERROR_MAP", 
    "EXAMPLES", 
    "SUCCESS_STATUSES", 
    "StagingDataAccessor", 
    "_doResponse", 
    "absolute_import", 
    "base", 
    "convert_data", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "from_iso", 
    "functools", 
    "generate_docstring_mapping", 
    "get_clan_error", 
    "get_exporter_error", 
    "get_global_map_error", 
    "get_ratings_error", 
    "get_spa_error", 
    "get_stronghold_error", 
    "get_wgsh_error", 
    "groupby", 
    "json", 
    "mapped_fields", 
    "preprocess_callback", 
    "timestamp_to_datetime", 
    "translate_field_names", 
    "urlencode", 
    "viewitems", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor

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

### client_request_lib.data_sources.staging.StagingDataAccessor._pack_promo_params

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.client_promo_log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_globalmap_stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_provinces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.staging.StagingDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, account_id, spa_token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.set_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.staging.StagingDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_position

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_year_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_clan_info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_get_frozen_vehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Vehicles

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_settings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### client_request_lib.data_sources.staging._doResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result, status_code, response_code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### client_request_lib.data_sources.staging.convert_data

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime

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

### client_request_lib.data_sources.staging.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time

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

### client_request_lib.data_sources.staging.dt_time.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return string in ISO 8601 format, HH:MM:SS[.mmmmmm][+HH:MM].

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time.strftime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

format -> strftime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.dt_time.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.from_iso

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iso_date)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.generate_docstring_mapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (field_mapping)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_clan_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_exporter_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_global_map_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_ratings_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_spa_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_stronghold_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.get_wgsh_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.groupby

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.groupby.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.staging.groupby"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.mapped_fields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.preprocess_callback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, service)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### client_request_lib.data_sources.staging.timestamp_to_datetime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.translate_field_names

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.urlencode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.staging.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.data_sources.staging.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- client_request_lib.data_sources.staging.dt_time - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.replace (Runtime class dictionary)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.dst (Runtime class dictionary)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.strftime (Runtime class dictionary)
- client_request_lib.data_sources.staging.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.dt_time.tzname (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.ctime (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.replace (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.utctimetuple (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.utcnow (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.date (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.now (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.dst (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.astimezone (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.strptime (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.fromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.utcfromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.combine (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.timetuple (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.time (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.timetz (Runtime class dictionary)
- client_request_lib.data_sources.staging.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.datetime.tzname (Runtime class dictionary)
- client_request_lib.data_sources.staging.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.staging.groupby - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.groupby.next (Runtime class dictionary)
- client_request_lib.data_sources.staging - **IMPORTS** -> json (Runtime module namespace reference)
- client_request_lib.data_sources.staging - **IMPORTS** -> client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.staging.StagingDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor._pack_promo_params (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.staging.StagingDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.staging - **IMPORTS** -> client_request_lib.exceptions (Runtime module namespace reference)
- client_request_lib.data_sources.staging - **IMPORTS** -> functools (Runtime module namespace reference)